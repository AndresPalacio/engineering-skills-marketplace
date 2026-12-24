"""Pruebas locales. El catálogo y sus pruebas se validan con archivos locales."""
import datetime as dt
import importlib.util
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins/eng-review/skills"
REVIEW = SKILLS / "eng-review"
SCRIPT = REVIEW / "scripts/review.py"
api = runpy.run_path(str(SCRIPT))
TODAY = dt.date(2026, 12, 23)


def example(path, lang="json"):
    text = path.read_text(encoding="utf-8")
    return text.split("```" + lang + "\n", 1)[1].split("\n```", 1)[0]


def invoke(*args, data):
    return subprocess.run([sys.executable, "-I", "-B", str(SCRIPT), *args],
                          input=data.encode(), capture_output=True, timeout=10)


class Packaging(unittest.TestCase):
    def test_catalog(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_bytes())
        plugins = [p["name"] for p in catalog["plugins"]]
        self.assertEqual(set(plugins), {"eng-analysis", "eng-review", "eng-quality", "eng-build"})
        self.assertEqual(set(plugins), {p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()})
        self.assertEqual(len(set(plugins)), len(plugins))
        names, references = set(), set()
        for p in catalog["plugins"]:
            self.assertEqual(p["source"], {"source": "local", "path": "./plugins/" + p["name"]})
            base = ROOT / p["source"]["path"]
            manifest = json.loads((base / ".codex-plugin/plugin.json").read_bytes())
            self.assertEqual(manifest["name"], p["name"])
            self.assertEqual(manifest["license"], "MIT")
            self.assertEqual(manifest["skills"], "./skills/")
            self.assertFalse({"hooks", "mcpServers", "apps"} & manifest.keys())
            found = set()
            for skill in (base / "skills").glob("*/SKILL.md"):
                doc = skill.read_text(encoding="utf-8")
                name = skill.parent.name
                self.assertIn(f"\nname: {name}\n", doc.split("\n---\n", 1)[0])
                self.assertNotIn(name, names)
                found.add(name)
                names.add(name)
                references.update(re.findall(r"\$([a-z]+-[a-z-]+)", doc))
            self.assertTrue(found)
            if p["name"] == "eng-analysis":
                self.assertEqual(found, {"eng-diff", "eng-audit", "eng-debt",
                                         "eng-suite", "eng-dashboard", "eng-proof"})
                self.assertTrue((base / "skills/_shared/common.md").is_file())
                self.assertTrue((base / "assets/logo.svg").is_file())
            for prompt in manifest["interface"]["defaultPrompt"]:
                calls = set(re.findall(r"\$([a-z]+-[a-z-]+)", prompt))
                self.assertTrue(calls & found, prompt)
                references.update(calls)
            for path in base.rglob("*.md"):
                for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                    if "://" not in target and not target.startswith("#"):
                        dest = (path.parent / target.split("#")[0]).resolve()
                        self.assertTrue(dest.is_relative_to(base) and dest.is_file(), dest)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"codex plugin add ([a-z-]+)@engineering-skills", readme)),
                         set(plugins))
        self.assertEqual(set(re.findall(r"\$([a-z]+-[a-z-]+)", readme)), names)
        self.assertFalse(references - names, references - names)
        self.assertEqual(len(names), 15)

    def test_only_local_resources(self):
        roots = [ROOT / "plugins", ROOT / ".agents", ROOT / "tests"]
        paths = [ROOT / "README.md"] + [file for root in roots for file in root.rglob("*")
                                       if file.is_file() and "__pycache__" not in file.parts]
        for path in paths:
            self.assertFalse(path.is_symlink(), path)
            self.assertTrue(path.resolve().is_relative_to(ROOT), path)
            content = path.read_text(encoding="utf-8")
            if path.suffix == ".svg":
                # El espacio de nombres del SVG identifica el formato.
                content = content.replace('xmlns="http:' + '//www.w3.org/2000/svg"', '')
            self.assertNotRegex(content, r'(?i)(?:https?://|git@)[a-z0-9]', path)
            if path.name == 'SKILL.md':
                for item in ("Modo local", "GIT_NO_LAZY_FETCH=1", "GIT_ALLOW_PROTOCOL=file", "--no-ext-diff --no-textconv"):
                    self.assertIn(item, content, path)
        for f in (ROOT / "plugins").glob("*/.codex-plugin/plugin.json"):
            data = json.loads(f.read_bytes())
            self.assertFalse({"homepage", "repository", "hooks", "mcpServers", "apps"} & data.keys())
            self.assertNotIn("websiteURL", data["interface"])

    def test_routing_is_shipped(self):
        base = ROOT / "plugins/eng-analysis/skills"
        routing = (base / "_shared/routing.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"\$([a-z]+-[a-z-]+)", routing)),
                         {p.parent.name for p in base.glob("*/SKILL.md")})
        for skill in base.glob("*/SKILL.md"):
            self.assertIn("../_shared/routing.md", skill.read_text(encoding="utf-8"))
        self.assertFalse((ROOT / "AGENTS.md").exists())

    def test_reader_guides(self):
        for path in (ROOT / "README.md", ROOT / "tests/README.md"):
            doc = path.read_text(encoding="utf-8")
            prose = re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", doc, flags=re.M | re.S)
            for target in re.findall(r"\]\(([^)]+)\)", prose):
                if "://" not in target and not target.startswith("#"):
                    dest = (path.parent / target.split("#")[0]).resolve()
                    self.assertTrue(dest.is_relative_to(ROOT) and dest.is_file(), dest)
        summary = (ROOT / "README.md").read_text(encoding="utf-8").split("\n\n", 2)[1]
        self.assertTrue(0 < len(summary) <= 350)
        self.assertNotRegex(summary, r"[\n`*]|PSPath|[A-Za-z]:[\\/]|/Users/")


class Health(unittest.TestCase):
    def setUp(self):
        doc = (SKILLS / "eng-health/SKILL.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```json\n(.*?)\n```", doc, re.S)
        self.graph, self.debt = map(json.loads, blocks)

    def test_cycle_and_its_scope(self):
        result = invoke("cycle", "-", data=json.dumps(self.graph))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["cycle"], ["casos", "sql", "facturas", "casos"])
        self.graph["edges"] = [["casos", "sql"], ["sql", "ventas"], ["ventas", "sql"]]
        self.assertIsNone(api["cycle"](self.graph)["cycle"])
        self.graph["edges"].append(["sql", "casos"])
        self.assertEqual(api["cycle"](self.graph)["cycle"], ["casos", "sql", "casos"])

    def test_invalid_edge_and_self_cycle(self):
        with self.assertRaises(ValueError):
            api["cycle"](dict(self.graph, edges=[["sql", "casos"]]))
        with self.assertRaises(ValueError):
            api["cycle"](dict(self.graph, edges=[["casos", "sql", "otro"]]))
        graph = dict(self.graph, to="casos", edges=[["casos", "casos"]])
        self.assertEqual(api["cycle"](graph)["cycle"], ["casos", "casos"])

    def test_payback_and_missing_estimates(self):
        result = invoke("debt", "-", data=json.dumps(self.debt))
        self.assertEqual(result.returncode, 0, result.stderr)
        row = json.loads(result.stdout)
        self.assertEqual((row["priority"], row["net_minutes"], row["break_even_repeats"]),
                         (4, 20, 5))
        self.assertIsNone(api["debt"](dict(self.debt, saving=5))["break_even_repeats"])
        self.assertIsNone(api["debt"](dict(self.debt, upkeep=None))["net_minutes"])
        self.assertIsNone(api["debt"](dict(self.debt, reach=None))["priority"])
        for change in (dict(impact=True), dict(reach=4), dict(cost=-1)):
            with self.assertRaises(ValueError):
                api["debt"](dict(self.debt, **change))


class Policy(unittest.TestCase):
    def setUp(self):
        self.item = json.loads(example(SKILLS / "eng-feedback/SKILL.md"))
        self.data = json.loads(example(REVIEW / "politica.md"))
        self.row = self.data["findings"][0]

    def report(self, config=None):
        return api["report"](config or {}, self.data, "muestra-1", TODAY)

    def test_report_cli(self):
        for revision, status in [("muestra-1", 1), ("otra", 2)]:
            result = invoke("report", "-", "--revision", revision, data=json.dumps(self.data))
            self.assertEqual(result.returncode, status, result.stderr)
            if status == 1:
                self.assertEqual(json.loads(result.stdout)["score"], 95)
        self.data["findings"] = []
        ok = invoke("report", "-", "--revision", "muestra-1", data=json.dumps(self.data))
        self.assertEqual(ok.returncode, 0, ok.stderr)

    def test_decision_is_independent_of_score(self):
        self.row.update(code="B1", severity="critical", path="src/service")
        result = self.report({"strictness": "legacy-friendly"})
        self.assertEqual((result["score"], result["decision"]), (92, "changes"))
        self.data["gaps"] = ["Pending storage check"]
        result = self.report()
        self.assertEqual((result["score"], result["decision"]), (None, "changes"))

    def test_partial_and_refuted(self):
        self.row["status"] = "open"
        self.assertIsNone(self.report()["score"])
        self.row["status"] = "refuted"
        with self.assertRaises(ValueError):
            self.report()
        self.row["recheck"] = "La ruta activa sí devuelve el cuerpo completo"
        self.assertEqual(self.report()["score"], 100)
        self.data["gaps"] = ["Faltan pruebas de las rutas alternativas"]
        self.assertEqual(self.report()["decision"], "incomplete")

    def test_incomplete_evidence(self):
        self.data["checks"] = []
        with self.assertRaises(ValueError):
            self.report()
        self.data["gaps"] = ["No arrancó el módulo"]
        self.assertIsNone(self.report()["score"])
        self.data["confirmed"] = [self.row]
        with self.assertRaises(ValueError):
            self.report()

    def test_filters_cannot_create_a_clean_report(self):
        for policy in [dict(ignore=["**/*.md"]), dict(disable=["D1"]), dict(focus=["R1"])]:
            result = self.report(policy)
            self.assertEqual(result["decision"], "incomplete")
            self.assertIsNone(result["score"])
            self.assertEqual(len(result["excluded"]), 1)

    def test_expiry_and_paths(self):
        policy = dict(suppress=[dict(risk="D1", pattern="**/*.md", reason="Transición",
                                     expires="2026-12-23")])
        self.assertEqual(len(self.report(policy)["excluded"]), 1)
        policy["suppress"][0]["expires"] = "2026-12-22"
        self.assertEqual(self.report(policy)["score"], 95)
        self.assertTrue(api["glob"]("docs/api/a.md", "docs/**/*.md"))
        self.assertFalse(api["glob"]("docs/api/a.md", "docs/*.md"))

    def test_reject_bad_rules(self):
        for bad in [dict(focus=["R1"], disable=["R2"]), dict(severity={"R9": "warning"}),
                    dict(disable=sorted(api["CODES"])), dict(ignore="*"), dict(strictness="none"),
                    dict(suppress=[dict(risk="R1", pattern="*.md")]), dict(custom_risks={"C0": {}})]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                api["validate"](bad)
        duplicate = invoke("--config", "-", "rules", data='{"version":1,"version":1}')
        self.assertEqual(duplicate.returncode, 2)

    def test_invalid_optional_field(self):
        self.row.update(status="refuted", recheck="Alternativa legal comprobada",
                        severity=float("inf"))
        invalid = invoke("report", "-", "--revision", "muestra-1", data=json.dumps(self.data))
        self.assertEqual(invalid.returncode, 2)
        self.assertFalse(invalid.stdout)

    def test_override_and_repeated_cause(self):
        cfg = dict(strictness="strict", severity={"D1": "critical"})
        self.assertEqual(self.report(cfg)["score"], 80)
        self.data["findings"].append(dict(self.row, code="B1"))
        with self.assertRaises(ValueError):
            self.report()

    def test_feedback_to_rule(self):
        result = invoke("learn", "-", data=json.dumps(self.item))
        self.assertEqual(result.returncode, 0, result.stderr)
        cfg = json.loads(result.stdout)
        self.assertIn(self.item["scope"], cfg["custom_risks"]["C2"]["question"])
        self.assertNotIn("source", cfg)
        self.row["code"] = "C2"
        self.assertEqual(self.report(cfg)["score"], 95)
        self.row["severity"] = "suggestion"
        with self.assertRaises(ValueError):
            self.report(cfg)
        with self.assertRaises(ValueError):
            api["learn"](cfg, self.item)

    def test_unproven_feedback(self):
        for item in [dict(self.item, accepted=False),
                     dict(self.item, control=self.item["incident"]),
                     dict(self.item, incident=self.item["control"])]:
            with self.assertRaises(ValueError):
                api["learn"]({}, item)
        with self.assertRaises(ValueError):
            api["learn"]({"focus": ["D1"]}, self.item)

    @unittest.skipUnless(importlib.util.find_spec("yaml"), "PyYAML opcional")
    def test_yaml_example_and_invalid_input(self):
        config = example(REVIEW / "politica.md", "yaml")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "config.yaml"
            path.write_text(config, encoding="utf-8")
            self.assertIn("C1", api["validate"](api["read_data"](path, True)))
            for value in ("focus: &a [R1]\ndisable: *a", "ignore: !tag x",
                          "version: 1\nversion: 1", "a: ["):
                path.write_text(value, encoding="utf-8")
                with self.assertRaises(ValueError):
                    api["read_data"](path, True)


if __name__ == "__main__":
    unittest.main()
