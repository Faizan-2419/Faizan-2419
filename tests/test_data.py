import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import fetch

CELL = '<td tabindex="0" data-ix="{i}" data-date="{d}" id="contribution-day-component-{r}-{c}" data-level="{l}" role="gridcell" class="ContributionCalendar-day"></td>'
TIP = '<tool-tip for="contribution-day-component-{r}-{c}" popover="manual">{t}</tool-tip>'


def page(counts):
    import datetime as dt
    cells, tips, d0 = "", "", dt.date(2026, 1, 4)
    for i, n in enumerate(counts):
        r, c = i % 7, i // 7
        d = d0 + dt.timedelta(days=i)
        cells += CELL.format(i=i, d=d, r=r, c=c, l=min(4, n))
        tips += TIP.format(r=r, c=c, t=(f"{n} contributions on {d}." if n else f"No contributions on {d}."))
    return cells + tips


class Calendar(unittest.TestCase):
    def test_parse_counts_and_grid(self):
        days = fetch.parse_calendar(page([0, 3, 0, 12, 1] + [0] * 360))
        self.assertEqual(len(days), 365)
        self.assertEqual((days[1]["count"], days[3]["count"], days[3]["level"]), (3, 12, 4))
        self.assertEqual((days[8]["weekday"], days[8]["week"]), (1, 1))

    def test_streaks_and_totals(self):
        days = fetch.parse_calendar(page([1, 1, 1, 0, 2, 2, 0, 5]))
        s = fetch.calendar_stats(days)
        self.assertEqual((s["total"], s["active_days"], s["longest_streak"], s["current_streak"]), (12, 6, 3, 1))
        self.assertEqual(s["best_day"]["count"], 5)

    def test_today_empty_does_not_break_current_streak(self):
        s = fetch.calendar_stats(fetch.parse_calendar(page([0, 4, 4, 0])))
        self.assertEqual(s["current_streak"], 2)


if __name__ == "__main__":
    unittest.main()
