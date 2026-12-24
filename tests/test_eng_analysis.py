"""Integridad del paquete de Codex y comprobaciones locales de sus herramientas."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1] / "plugins/eng-analysis"
SKILLS = ROOT / "skills"
# Rutas POSIX ordenadas en UTF-8, NUL y SHA-256 binario por archivo.
SNAPSHOT = "09214b803f72c16909413827ca92f34bc467478e7f2afe7e7f052b1fac8a5d9f"


def check_snapshot():
    digest = hashlib.sha256()
    files = []
    for path in ROOT.rglob("*"):
        if path.is_symlink():
            raise AssertionError(f"Enlace inesperado en {path.name}")
        if path.is_file() and "__pycache__" not in path.parts:
            files.append(path.relative_to(ROOT).as_posix())
    for name in sorted(files):
        digest.update(name.encode() + b"\0" + hashlib.sha256((ROOT / name).read_bytes()).digest())
    if len(files) != 147 or digest.hexdigest() != SNAPSHOT:
        raise AssertionError("El contenido de Engineering Analysis difiere de la versión fijada")


class EngineeringAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        check_snapshot()

    def test_local_files(self):
        self.assertEqual(len(list(SKILLS.glob("*/SKILL.md"))), 6)
        self.assertEqual(json.loads((ROOT / ".codex-plugin/plugin.json").read_bytes())["version"], "3.0.2")
        self.assertFalse((ROOT / "hooks").exists())

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.env = dict(os.environ, TEMP=tmp.name, TMP=tmp.name, TMPDIR=tmp.name)
        for key in ("NODE_OPTIONS", "NODE_PATH", "LEAN_PATH", "LEAN_SRC_PATH"):
            self.env.pop(key, None)

    def node(self, *args, stdin="", expected=0):
        if not shutil.which("node"):
            self.skipTest("Se necesita Node.js 20+")
        run = subprocess.run(["node", *args], cwd=self.work, env=self.env,
                             input=stdin.encode(), capture_output=True, timeout=95)
        self.assertEqual(run.returncode, expected, (run.stdout, run.stderr))
        return json.loads(run.stdout)

    def test_dependency_and_debt(self):
        helpers = (SKILLS / "_shared/checks.mjs").as_uri()
        program = """
        import { cycleThrough, debtEstimate } from %s;
        const graph = [['db','core'],['core','app'],['app','db']];
        console.log(JSON.stringify([
          cycleThrough(graph, 'core','app'),
          cycleThrough(graph.slice(0,2), 'core','app'),
          debtEstimate({pain:[1,2], spread:3, setup:90, saved:25, upkeep:5})
        ]));
        """ % json.dumps(helpers)
        result = self.node("--input-type=module", "-e", program)
        self.assertEqual(result, [["core", "app", "db", "core"], None,
                                  {"priority": [3, 6], "breakEven": 5}])

    def test_documented_matrix(self):
        base = SKILLS / "eng-suite"
        guide = (base / "evidence.md").read_text(encoding="utf-8")
        section = guide.split("## Matrix and reconciliation\n", 1)[1]
        sample = section.split("```json\n", 1)[1].split("\n```", 1)[0]
        program = """
        import { assessMatrix } from %s;
        import { fingerprint } from %s;
        import { readFileSync } from 'node:fs';
        const data = JSON.parse(readFileSync(0, 'utf8'));
        const assess = () => assessMatrix(data, fingerprint(data), [[0], [1]]);
        const [row] = data.rows;
        const agreed = assess();
        delete row.agrees;
        const unknown = assess();
        row.agrees = false;
        console.log(JSON.stringify([agreed, unknown, assess()]));
        """ % tuple(json.dumps((base / "scripts" / name).as_uri())
                    for name in ("behavior-grid.mjs", "portable-obligations.mjs"))
        agreed, unknown, refuted = self.node("--input-type=module", "-e", program, stdin=sample)
        self.assertEqual([c["rate"] for c in agreed["comparisons"]], [0, 100])
        self.assertEqual(unknown["unresolved"], [1])
        self.assertEqual([c["rate"] for c in unknown["comparisons"]], [None, None])
        self.assertEqual(refuted["refuted"], [1])
        self.assertEqual(refuted["groups"], [])

    def test_surviving_edit(self):
        script = SKILLS / "eng-suite/scripts/check-witness.mjs"
        data = {"cutoff": "const ready = n => n < 3;", "first": 1, "range": [0, 6],
                "controls": [[[2], True], [[4], False]]}
        self.assertIn("3", self.node(script, stdin=json.dumps(data))["groups"])
        data["controls"].append([[3], False])
        self.assertEqual(self.node(script, stdin=json.dumps(data))["groups"], {})

    def test_dashboard_and_incomplete_scan(self):
        script = SKILLS / "eng-dashboard/scripts/deliver-dashboard.mjs"
        dims = {k: {"status": "assessed", "findings": []}
                for k in ("pr", "architecture", "debt", "test")}
        ledger = {"strictness": "balanced", "hasDiff": True, "dimensions": dims}
        guide = (SKILLS / "eng-dashboard/health-guide.md").read_text(encoding="utf-8")
        template = guide.split("````markdown\n", 1)[1].split("\n````", 1)[0]
        draft = template.replace("[project name or directory]", "Control") + "\n"
        for label in ("**Composite Score:** 100/100", "Composite unavailable"):
            out = self.node(script, "inline", stdin=json.dumps(ledger) + "\n" + draft)
            self.assertIn(label, out["report"])
            self.assertTrue(out["receipt"]["valid"])
            self.assertEqual(out["receipt"]["reportSha256"],
                             hashlib.sha256(out["report"].encode()).hexdigest())
            dims["test"] = {"status": "unassessed", "reason": "Missing test inventory"}

    def test_no_implicit_toolchain_install(self):
        script = SKILLS / "eng-proof/scripts/run.mjs"
        (self.work / "source.py").write_text("def f(n): return n > 0", encoding="utf-8")
        (self.work / "contract.json").write_text("{}", encoding="utf-8")
        self.env["ENG_LEAN_BIN"] = str(self.work / "missing-tool")
        result = self.node(script, "lean_review", "source.py", "contract.json", expected=2)
        self.assertEqual(result["status"], "unverified")
        self.assertIn("Installer shims", result["reason"])

    def test_lean_predicate(self):
        if not (shutil.which("python3") and shutil.which("node") and
                (os.environ.get("ENG_LEAN_BIN") or shutil.which("lean"))):
            self.skipTest("Se necesitan python3, Lean y Node.js para la prueba formal")
        script = SKILLS / "eng-proof/scripts/run.mjs"
        spec = {"function": "eligible", "parameter": "count",
                "reference": "Example policy", "predicate": "count >= 12"}
        (self.work / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
        for expression, status, code in (("count >= 12", "verified", 0),
                                         ("count > 12", "counterexample", 1),
                                         ("abs(count) >= 12", "unverified", 2)):
            source = f"def eligible(count):\n    return {expression}\n".encode()
            (self.work / "example.py").write_bytes(source)
            out = self.node(script, "lean_review", "example.py", "spec.json", expected=code)
            self.assertEqual(out["status"], status)
            self.assertEqual(out["checkerExit"], code)
            if code == 2:
                self.assertEqual(out["consistency"], "incomplete")
                self.assertIsNone(out["replayExit"])
            else:
                self.assertEqual(out["consistency"], "consistent")
                self.assertEqual(out["replayExit"], 0)
                self.assertEqual(out["source_sha256"], hashlib.sha256(source).hexdigest())
                self.assertEqual(out["contract"], spec)


if __name__ == "__main__":
    unittest.main()
