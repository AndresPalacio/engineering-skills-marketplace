"""Política de revisión. Lee datos locales explícitos y emite JSON por stdout."""
import argparse
from collections import deque
import datetime as dt
import fnmatch
import json
from pathlib import Path
import re
import sys

LEVELS = ("critical", "warning", "suggestion")
POINTS = {"strict": (20, 8, 2), "balanced": (15, 5, 1), "legacy-friendly": (8, 3, 1)}
CODES = {f"{kind}{n}" for kind in "RT" for n in range(1, 7)} | {"B1", "D1"}
LIMIT = 1024 * 1024


def require(value, message):
    if not value:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def fields(obj, keys, label):
    require(isinstance(obj, dict), f"{label} debe ser un objeto")
    for key in keys:
        require(nonempty(obj.get(key)), f"{label}.{key} vacío")


def strings(items, key):
    require(isinstance(items, list) and all(nonempty(x) for x in items),
            f"{key} debe ser una lista de textos")
    return items


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(nonempty(key) and key not in result, "Clave vacía, duplicada o no textual")
        result[key] = value
    return result


def invalid_number(_):
    raise ValueError("Número inválido en JSON")


def read_data(name, allow_yaml=False):
    if name == "-":
        raw = sys.stdin.buffer.read(LIMIT + 1)
    else:
        path = Path(name)
        require(path.is_file() and not path.is_symlink(), "Se necesita un archivo regular")
        with path.open("rb") as stream:
            raw = stream.read(LIMIT + 1)
    require(len(raw) <= LIMIT, "Máximo 1 MiB por entrada")
    text = raw.decode("utf-8-sig")
    if not allow_yaml or text.lstrip().startswith(("{", "[")):
        return json.loads(text, object_pairs_hook=unique, parse_constant=invalid_number)
    try:
        import yaml
    except ImportError:
        raise ValueError("El YAML en bloque requiere PyYAML. También se admite JSON.") from None

    class RulesLoader(yaml.BaseLoader):
        # Solo textos, listas y mapas. Sin objetos, referencias ni etiquetas.
        def compose_node(self, parent, index):
            event = self.peek_event()
            require(not event.anchor and not getattr(event, "tag", None),
                    "No se admiten anclas, alias ni etiquetas YAML")
            return super().compose_node(parent, index)

        def construct_mapping(self, node, deep=False):
            return unique(self.construct_pairs(node, deep=True))

    try:
        loader = RulesLoader(text)
        try:
            return loader.get_single_data()
        finally:
            loader.dispose()
    except yaml.YAMLError:
        raise ValueError("YAML inválido") from None


def date(value):
    require(isinstance(value, str), "Usa fechas AAAA-MM-DD")
    return dt.date.fromisoformat(value)


def validate(cfg):
    fields(cfg, [], "config")
    allowed = {"version", "strictness", "focus", "disable", "ignore", "severity",
               "suppress", "custom_risks"}
    require(not cfg.keys() - allowed, "Clave de configuración no reconocida")
    require(str(cfg.get("version", 1)) == "1", "Se requiere version 1")
    require(cfg.get("strictness", "balanced") in POINTS, "strictness inválido")
    custom = cfg.get("custom_risks", {})
    fields(custom, [], "custom_risks")
    for code, risk in custom.items():
        require(re.fullmatch(r"C[1-9][0-9]*", code), "Código personalizado inválido")
        fields(risk, ["name", "question"], code)
        require(set(risk) == {"name", "question", "symptoms", "severity"},
                "Estructura incorrecta de riesgo")
        require(strings(risk["symptoms"], "symptoms"), "Faltan síntomas")
        levels = risk["severity"]
        fields(levels, [], "severity")
        require(levels and set(levels) <= set(LEVELS) and all(map(nonempty, levels.values())),
                "Se requiere al menos un criterio de severidad")
    codes = CODES | set(custom)
    focus = set(strings(cfg.get("focus", []), "focus"))
    disabled = set(strings(cfg.get("disable", []), "disable"))
    require(not (disabled and focus), "Usa focus o disable")
    strings(cfg.get("ignore", []), "ignore")
    overrides = cfg.get("severity", {})
    fields(overrides, [], "severity")
    require((focus | disabled | set(overrides)) <= codes, "Código de riesgo desconocido")
    require(all(x in LEVELS for x in overrides.values()), "Severidad desconocida")
    require(isinstance(cfg.get("suppress", []), list), "suppress debe ser una lista")
    for entry in cfg.get("suppress", []):
        fields(entry, ["risk", "pattern", "reason"], "suppress")
        require(entry["risk"] in codes, "Supresión de código inexistente")
        require(set(entry) <= {"risk", "pattern", "reason", "date", "expires"},
                "Campo de supresión inválido")
        for key in ("date", "expires"):
            if key in entry:
                date(entry[key])
        if "date" in entry and "expires" in entry:
            require(date(entry["date"]) <= date(entry["expires"]), "Fechas invertidas")
    active = (focus or codes) - disabled
    require(active, "No hay riesgos activos")
    return active


def learn(cfg, item):
    """Genera una propuesta completa sin escribir ni aplicar una regla."""
    validate(cfg)
    fields(item, ["id", "source", "scope"], "feedback")
    require(item.get("accepted") is True, "Comentario sin confirmar")
    for name in ("incident", "control"):
        case = item.get(name)
        fields(case, ["input", "expected", "observed", "evidence"], name)
        matches = case["expected"].strip() == case["observed"].strip()
        require(matches == (name == "control"), f"{name} no demuestra el contraste")
    require(item["incident"]["input"].strip() != item["control"]["input"].strip(),
            "El control debe variar una condición")
    code = item["id"]
    known = cfg.get("custom_risks", {})
    require(code not in known, "El identificador ya existe")
    risk = item.get("risk")
    fields(risk, ["name", "question"], "risk")
    require(all(r["question"].strip().casefold() != risk["question"].strip().casefold()
                for r in known.values()), "La pregunta ya existe")
    scoped = dict(risk, question=item["scope"].strip() + " — " + risk["question"].strip())
    require(all(r["question"].strip().casefold() != scoped["question"].casefold()
                for r in known.values()), "La pregunta ya existe en el mismo alcance")
    out = dict(cfg, custom_risks={**known, code: scoped})
    require(code in validate(out), "focus excluiría la propuesta. Revisa el alcance.")
    return out


def glob(path, pattern):
    # '*' solo consume un segmento. '**' también cubre cero directorios.
    parts = path.split("/")
    active = {0}
    for part in pattern.split("/"):
        if part == "**":
            if active:
                active = set(range(min(active), len(parts) + 1))
        else:
            active = {i + 1 for i in active
                      if i < len(parts) and fnmatch.fnmatchcase(parts[i], part)}
    return len(parts) in active


def exclusion(cfg, active, code, path, today):
    if code not in active:
        return "focus/disable"
    if any(glob(path, mask) for mask in cfg.get("ignore", [])):
        return "ignore"
    for rule in cfg.get("suppress", []):
        if rule["risk"] == code and glob(path, rule["pattern"]):
            if "date" in rule and date(rule["date"]) > today:
                continue
            if "expires" not in rule or today <= date(rule["expires"]):
                return rule["reason"]
    return None


def report(cfg, data, expected, today):
    active = validate(cfg)
    fields(data, ["revision"], "review")
    require(set(data) == {"revision", "checks", "gaps", "findings"},
            "Usa únicamente revision, checks, gaps y findings en el informe")
    require(data["revision"] == expected, "Revisión distinta de la esperada")
    checks = strings(data.get("checks"), "checks")
    gaps = strings(data.get("gaps"), "gaps")
    require(checks or gaps, "Faltan comprobaciones o límites")
    rows = data.get("findings")
    require(isinstance(rows, list), "Falta la lista de hallazgos")
    confirmed, pending, excluded, dismissed = [], [], [], []
    seen = set()
    for row in rows:
        fields(row, ["cause", "code", "path", "status", "evidence"], "finding")
        require(set(row) <= {"cause", "code", "path", "status", "evidence", "location",
                             "expected", "observed", "impact", "fix", "control",
                             "severity", "recheck"}, "Campo de hallazgo desconocido")
        code, path = row["code"], row["path"]
        require(code in CODES or code in cfg.get("custom_risks", {}), "Riesgo desconocido")
        require("\\" not in path and ":" not in path and
                all(p not in ("", ".", "..") for p in path.split("/")), "Ruta relativa inválida")
        cause = row["cause"].strip().casefold()
        require(cause not in seen, "Causa duplicada. Consolida antes de puntuar.")
        seen.add(cause)
        status = row["status"]
        require(status in ("confirmed", "refuted", "open"), "Veredicto desconocido")
        require(all(nonempty(value) for value in row.values()), "Se esperan campos de texto")
        if "severity" in row:
            require(row["severity"] in LEVELS, "Severidad desconocida")
        if status == "confirmed":
            fields(row, ["location", "expected", "observed", "impact", "fix", "control"], "hallazgo")
            require(row["expected"].strip() != row["observed"].strip(), "Sin diferencia")
            require(row.get("severity") in LEVELS, "Falta severidad")
            if code in cfg.get("custom_risks", {}):
                require(row["severity"] in cfg["custom_risks"][code]["severity"],
                        "Nivel sin criterio en el riesgo personalizado")
        if status == "refuted":
            fields(row, ["recheck"], "descarte")
        reason = exclusion(cfg, active, code, path, today)
        if reason:
            excluded.append(dict(row, excluded_by=reason))
        elif status == "open":
            pending.append(row)
        elif status == "refuted":
            dismissed.append(row)
        else:
            level = cfg.get("severity", {}).get(code, row["severity"])
            confirmed.append(dict(row, effective=level))
    confirmed.sort(key=lambda row: LEVELS.index(row["effective"]))
    weights = POINTS[cfg.get("strictness", "balanced")]
    cost = sum(weights[LEVELS.index(row["effective"])] for row in confirmed)
    if excluded and len(excluded) == len(rows):
        gaps = [*gaps, "La política excluye todas las causas registradas"]
    incomplete = bool(gaps or pending or not checks)
    changes = any(row["effective"] != "suggestion" for row in confirmed)
    return {"revision": expected, "checks": checks, "gaps": gaps, "confirmed": confirmed,
            "open": pending, "refuted": dismissed, "excluded": excluded,
            "active": sorted(active), "score": None if incomplete else max(0, 100 - cost),
            "decision": "changes" if changes else "incomplete" if incomplete else "reviewed"}


def cycle(graph):
    """Busca el camino de vuelta en una sola vista del grafo aportado."""
    fields(graph, ["relation", "context", "from", "to"], "graph")
    require(set(graph) == {"relation", "context", "from", "to", "edges"},
            "Se requiere una única relación y configuración")
    edges = graph["edges"]
    require(isinstance(edges, list), "edges debe ser una lista")
    adj = {}
    for edge in edges:
        require(len(strings(edge, "edge")) == 2, "Cada arista requiere origen y destino")
        a, b = edge
        adj.setdefault(a, []).append(b)
    start, target = graph["from"], graph["to"]
    require(target in adj.get(start, []), "La dependencia consultada falta en el grafo")
    queue = deque([target])
    previous = {target: None}
    while queue and start not in previous:
        current = queue.popleft()
        for node in adj.get(current, []):
            if node not in previous:
                previous[node] = current
                queue.append(node)
    path = None
    if start in previous:
        path = []
        node = start
        while node is not None:
            path.append(node)
            node = previous[node]
        path = [start, *reversed(path)]
    return {"context": graph["context"], "relation": graph["relation"], "cycle": path}


def debt(entry):
    """Estima prioridad y amortización solo a partir de medidas aportadas."""
    fields(entry, ["cause", "evidence"], "debt")
    require(set(entry) <= {"cause", "evidence", "impact", "reach", "cost", "saving", "upkeep"},
            "Campo de deuda desconocido")
    scores = [entry.get(k) for k in ("impact", "reach")]
    times = [entry.get(k) for k in ("cost", "saving", "upkeep")]
    for v in scores:
        require(v is None or (type(v) is int and 1 <= v <= 3), "Factor fuera de 1..3")
    for v in times:
        require(v is None or (type(v) is int and v >= 0), "Usa minutos enteros no negativos")
    priority = None if None in scores else scores[0] * scores[1]
    net = repeats = None
    if None not in times:
        cost, saving, upkeep = times
        net = saving - upkeep
        if net > 0:
            repeats = (cost + net - 1) // net
    return {"cause": entry["cause"], "priority": priority,
            "net_minutes": net, "break_even_repeats": repeats}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", help=".eng-review.yaml de confianza, JSON o YAML")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("rules")
    for name in ("learn", "cycle", "debt"):
        commands.add_parser(name).add_argument("file")
    review = commands.add_parser("report")
    review.add_argument("file")
    review.add_argument("--revision", required=True)
    args = parser.parse_args()
    try:
        if args.action in ("cycle", "debt"):
            require(not args.config, "Este cálculo no utiliza la política")
        cfg = read_data(args.config, allow_yaml=True) if args.config else {}
        if args.action == "rules":
            result = {"active": sorted(validate(cfg)), "policy": cfg}
        elif args.action == "learn":
            result = learn(cfg, read_data(args.file))
        elif args.action == "cycle":
            result = cycle(read_data(args.file))
        elif args.action == "debt":
            result = debt(read_data(args.file))
        else:
            result = report(cfg, read_data(args.file), args.revision, dt.datetime.now(dt.timezone.utc).date())
        print(json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False))
        return int(result.get("decision", "reviewed") != "reviewed")
    except (OSError, ValueError, TypeError, RecursionError, OverflowError) as error:
        print(f"Entrada inválida: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
