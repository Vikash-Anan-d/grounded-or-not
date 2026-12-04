import unittest
from pathlib import Path
from checker import check

ROOT = Path(__file__).parent
POLICY = (ROOT / "examples/policy.txt").read_text(encoding="utf-8-sig")

def answer(name):
    return (ROOT / "examples" / name).read_text(encoding="utf-8-sig")

class CheckerExamples(unittest.TestCase):
    def test_supported(self):
        self.assertEqual(check(POLICY, answer("supported.txt"))[0].status, "supported")
    def test_unsupported(self):
        self.assertEqual(check(POLICY, answer("unsupported.txt"))[0].status, "unsupported")
    def test_mixed_supported_and_uncertain_claims(self):
        verdicts = check(POLICY, answer("mixed.txt"))
        self.assertEqual([v.status for v in verdicts], ["supported", "uncertain"])

if __name__ == "__main__":
    unittest.main()
