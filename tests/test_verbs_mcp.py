import sys, unittest, json
sys.path.insert(0,"src")
from maharat.verbs import conjugate, MSA_FORMS, VERBS
from maharat.mcp_server import handle
class Verbs(unittest.TestCase):
    def test_ana_no_hamza(self):
        self.assertEqual(conjugate("ذهب","ana","present"),"بروح")
        self.assertEqual(conjugate("ذهب","ana","future"),"هروح")
        self.assertEqual(conjugate("ذهب","ana","present_neg"),"مش بروح")
    def test_past_full(self):
        self.assertEqual(conjugate("ذهب","howwa","past"),"راح")
        self.assertEqual(conjugate("ذهب","homma","past"),"راحوا")
        self.assertEqual(conjugate("ذهب","homma","past_neg"),"ماراحوش")
    def test_no_fake_keys(self):
        self.assertFalse(any(k[-1].isdigit() for k in VERBS))
    def test_no_fake_forms(self):
        for bad in ("يكل","نكل","تكل"): self.assertNotIn(bad,MSA_FORMS)
    def test_unknown_none(self): self.assertIsNone(conjugate("طير","ana","present"))
class Mcp(unittest.TestCase):
    def test_bad_input_survives(self):
        r=handle({"id":1,"method":"tools/call","params":{"name":"number_to_egyptian_words","arguments":{"text":"١٢٥٠ جنيه"}}})
        self.assertIn("error",r)
        r2=handle({"id":2,"method":"tools/call","params":{"name":"conjugate_egyptian","arguments":{"verb":"ذهب","person":"ehna","tense":"past_neg"}}})
        self.assertIn("ماروحناش",r2["result"]["content"][0]["text"])
    def test_schemas(self):
        tools={t["name"]:t["inputSchema"] for t in handle({"id":1,"method":"tools/list"})["result"]["tools"]}
        self.assertIn("verb",tools["conjugate_egyptian"]["properties"])
        self.assertIn("number",tools["number_to_egyptian_words"]["properties"])
        self.assertIn("direction",tools["bidi_wrap"]["properties"])
        self.assertEqual(len(tools),16)
