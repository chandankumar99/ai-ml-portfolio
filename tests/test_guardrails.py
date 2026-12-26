import importlib.util
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
def load(slug):
    name = "demo_" + slug.replace("-","_")
    spec = importlib.util.spec_from_file_location(name, ROOT/"projects"/slug/"demo.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

class Guardrails(unittest.TestCase):
    def test_self_heal(self):
        d=load("01-agentic-self-healing")
        self.assertEqual(d.investigate("service_crash",d.Evidence(True,False,True,True,True))["outcome"],"validated_recovery")
        self.assertEqual(d.investigate("service_crash",d.Evidence(True,True,True,True,True))["action"],"none")
        self.assertEqual(d.investigate("service_crash",d.Evidence(False,None,True,True,True))["outcome"],"escalate")
        self.assertEqual(d.investigate("service_crash",d.Evidence(True,False,True,False,True))["action"],"none")
        self.assertEqual(d.investigate("service_crash",d.Evidence(True,False,True,True,False))["outcome"],"escalate")
        self.assertEqual(d.investigate("fatal_error",d.Evidence(True,False,True,True,True))["action"],"none")
    def test_rag(self):
        d=load("02-rag-alert-intelligence")
        self.assertEqual(d.answer("How many MongoDB alerts?")["count"],3)
        self.assertEqual(d.answer("satellite navigation")["evidence"],[])
    def test_dba(self):
        d=load("03-agentic-dba-assistant")
        self.assertEqual(d.ask("drop database","mysql")["status"],"refused")
        self.assertEqual(d.ask("check health","postgresql")["status"],"ok")
    def test_rca(self):
        d=load("05-ai-assisted-rca")
        import datetime
        result=d.analyze(datetime.datetime(2025,1,1,5,0,tzinfo=datetime.timezone.utc))
        self.assertEqual(result["confidence"],"unconfirmed")
        self.assertNotIn("E5", [e[0] for e in result["timeline"]])
    def test_nl_sql(self):
        d=load("11-heatwave-genai")
        self.assertEqual(d.analyze("total sales")["rows"],[(460,)])
        self.assertEqual(d.analyze("drop table sales")["status"],"refused")

if __name__ == "__main__":
    unittest.main()
