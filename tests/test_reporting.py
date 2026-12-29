"""Validate the latest quality dashboard and its bilingual presentation."""
from playwright.sync_api import expect

class TestQualityReporting:
    """Verify that published quality evidence is coherent and accessible."""

    def test_quality_report(self, bloom):
        """Verify unique report, consistent totals, eight responsibility groups and translation."""
        bloom.open("testing")
        report = bloom.page.locator("#latest-report")
        expect(report).to_have_count(1)
        expect(report).to_be_visible()
        values = report.locator(".report-stat strong").all_text_contents()
        total, passed, failed = map(int, values[:3])
        assert total >= 0 and passed + failed <= total
        assert abs(float(values[3].rstrip("%")) - (100 * passed / total if total else 0)) < 0.01
        expect(report.locator(".report-check")).to_have_count(8)
        bloom.switch_language()
        expect(report.locator("#report-title")).to_have_text("Ultimul raport de calitate verificat")
