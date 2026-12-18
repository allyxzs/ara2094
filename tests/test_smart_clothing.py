import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from http.server import HTTPServer
from smart_clothing.core import chart_svg, demo_garments, garment_score, plan, runtime_hours, wash_remaining
from smart_clothing.server import Handler
from smart_clothing.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class Core(unittest.TestCase):
    def test_demo_score(self):
        r = plan(demo_garments())
        self.assertAlmostEqual(r["score"], 51.1, delta=0.06)
        self.assertEqual(len(r["items"]), 4)
    def test_runtime(self):
        self.assertEqual(runtime_hours({"heatingW": 12, "batteryWh": 96}), 8.0)
        self.assertEqual(runtime_hours({"heatingW": 0, "batteryWh": 96}), 0.0)
    def test_wash_remaining_floor(self):
        self.assertEqual(wash_remaining({"washCycles": 99, "washLimit": 50}), 0)
    def test_score_bounds(self):
        g = {"name": "x", "heatingW": 1, "batteryWh": 100, "sensors": 9, "washCycles": 0, "washLimit": 50}
        self.assertLessEqual(garment_score(g), 100)
    def test_flags(self):
        joined = "|".join(plan(demo_garments())["flags"])
        self.assertIn("washes left", joined)
        self.assertIn("without water resistance", joined)
        self.assertIn("under 4h", joined)
    def test_validation(self):
        for bad in ([], [{"name": ""}], [{"name": "x", "heatingW": -1, "batteryWh": 1, "sensors": 1, "washCycles": 1}]):
            with self.assertRaises(ValueError):
                plan(bad)
    def test_sorted(self):
        scores = [it["score"] for it in plan(demo_garments())["items"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
    def test_chart_deterministic(self):
        r = plan(demo_garments())
        self.assertEqual(chart_svg(r), chart_svg(r))
        self.assertIn("#818cf8", chart_svg(r))

class I18nAndReadmes(unittest.TestCase):
    def test_i18n_parity(self):
        m = re.search(r"/\*I18N\*/(.*?)/\*/I18N\*/", PAGE, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        for lang in ("en", "pt", "es"):
            self.assertEqual(sorted(d[lang]), sorted(d["en"]))
            self.assertTrue(all(d[lang].values()))
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara2094-lang"):
            self.assertIn(want, PAGE)
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png", "assets/grafico.svg"):
                self.assertIn(link, text, f + " " + link)

class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, json.loads(r.read())
    def test_health(self):
        status, body = self.get("/api/health")
        self.assertEqual((status, body), (200, {"ok": True, "agente": "ara2094", "porta": 20940}))
    def test_demo_and_post(self):
        self.assertEqual(len(self.get("/api/demo")[1]["items"]), 4)
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/plan",
            data=json.dumps({"garments": demo_garments()[:1]}).encode(),
            headers={"content-type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            self.assertEqual(r.status, 200)
        bad = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/plan",
            data=b'{"garments": []}', headers={"content-type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad)
        self.assertEqual(ctx.exception.code, 400)

if __name__ == "__main__":
    unittest.main()
