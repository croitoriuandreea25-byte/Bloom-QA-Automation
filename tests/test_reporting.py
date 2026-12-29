"""Readable historical QA evidence."""
import pytest
from playwright.sync_api import expect
from tests.constants import PAGES


class TestQualityReporting:
    """Readable historical QA evidence."""

    def test_quality_report(self, bloom):
        """Verify historical report content and Romanian translation."""
        bloom.open("testing")
        report = bloom.page.locator(".qa-report")
        expect(report).to_be_visible()
        expect(report).to_contain_text("33/33")
        expect(report).to_contain_text("Historical baseline")
        expect(report.locator(".report-check")).to_have_count(4)
        bloom.switch_language()
        expect(report).to_contain_text("Raport de calitate")
