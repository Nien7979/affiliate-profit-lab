import unittest
from src.lab import ChannelDay, Lab

class TestLab(unittest.TestCase):
    def test_missing_is_not_zero(self):
        r = ChannelDay("shopee", "2026-12-21")
        self.assertIsNone(r.net_profit()); self.assertIsNone(r.profit_per_hour())
    def test_profit(self):
        r = ChannelDay("tiktok", "2026-12-21", revenue=500_000, cost=100_000, hours=4,
                       clicks=200, orders=10)
        self.assertEqual(r.net_profit(), 400_000)
        self.assertEqual(r.profit_per_hour(), 100_000)
        self.assertEqual(r.conversion_rate(), 5.0)
    def test_pending_separate(self):
        lab = Lab(); lab.add(ChannelDay("shopee", "2026-12-21", revenue=0, cost=0, pending=90_000))
        self.assertEqual(lab.total_net(), 0); self.assertEqual(lab.total_pending(), 90_000)
    def test_best_and_report(self):
        lab = Lab()
        lab.add(ChannelDay("shopee", "2026-12-21", revenue=300_000, cost=0, hours=3))
        lab.add(ChannelDay("tiktok", "2026-12-21", revenue=300_000, cost=0, hours=1))
        lab.add(ChannelDay("youtube", "2026-12-21"))
        self.assertEqual(lab.best_channel(), "tiktok")
        report = lab.morning_report()
        self.assertIn("youtube", report); self.assertIn("chưa đối soát", report)
    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            Lab().add(ChannelDay("x", "2026-12-21", revenue=-1))

if __name__ == "__main__": unittest.main()
