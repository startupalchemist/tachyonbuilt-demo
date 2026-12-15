import unittest
from app import review_change

class DemoTest(unittest.TestCase):
    def test_budget(self):
        self.assertEqual(review_change({"cost": 6000}, 5000), "budget_escalation")
    def test_approval(self):
        self.assertEqual(review_change({"cost": 1200}, 5000), "pending_approval")

if __name__ == '__main__':
    unittest.main()
