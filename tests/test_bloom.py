import pytest
from pathlib import Path
from playwright.sync_api import expect
from pages.bloom import BloomPage

@pytest.fixture
def bloom(page, base_url):
    return BloomPage(page, base_url)

@pytest.mark.parametrize("name", ["index","collection","about","portfolio","case-studies","contact","testing"])
@pytest.mark.parametrize("width", [320,375,768,1440])
def test_localization_responsive(bloom, name, width):
    page = bloom.page
    page.set_viewport_size({"width":width,"height":900})
    bloom.open(name)
    for lang in ["en","ro"]:
        expect(page.locator("html")).to_have_attribute("lang",lang)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert page.locator("[data-en][data-ro]").evaluate_all("(els,l)=>els.every(e=>e.textContent===e.dataset[l])",lang)
        bloom.switch_language()

def test_catalog(bloom):
    bloom.open("collection")
    page = bloom.page
    expect(page.locator("#catalog article")).to_have_count(7)
    ids = "mtjnzj cubhp uqyqcf dxwcvl rooxip ypcraa zuocau yzddjg oblilj jnkij itrbqu fkoqixg sydycs jppewp hoctty".split()
    assert set(page.locator("#catalog a").evaluate_all("a=>a.map(e=>e.href)")) == {"https://andreeacraft8.gumroad.com/l/"+x for x in ids}
    expect(page.locator('#catalog a[data-en="Romanian"]')).to_have_count(7)
    bloom.switch_language()
    bloom.open("portfolio")
    expect(page.locator("html")).to_have_attribute("lang","ro")

def test_keyboard(bloom):
    bloom.open("index")
    bloom.page.keyboard.press("Tab")
    expect(bloom.page.locator(":focus")).to_have_attribute("href","#main")

@pytest.mark.parametrize("width",[375,768,1440])
def test_screenshot(bloom,width):
    bloom.page.set_viewport_size({"width":width,"height":900})
    bloom.open("index")
    out=Path("reports/screenshots")
    out.mkdir(parents=True,exist_ok=True)
    bloom.page.screenshot(path=str(out/f"home-{width}.png"),full_page=True)


PAGES = ["index", "collection", "about", "portfolio", "case-studies", "contact", "testing"]

@pytest.mark.parametrize("name", PAGES)
def test_page_structure(bloom, name):
    bloom.open(name)
    page = bloom.page
    expect(page.locator("main")).to_have_count(1)
    expect(page.locator("h1")).to_have_count(1)
    expect(page.locator("footer")).to_have_count(1)
    assert page.title().strip()
    ids = page.locator("[id]").evaluate_all("els => els.map(e => e.id)")
    assert len(ids) == len(set(ids))

@pytest.mark.parametrize("name", PAGES)
def test_navigation_and_footer(bloom, name):
    bloom.open(name)
    page = bloom.page
    for target in PAGES:
        expect(page.locator(f'nav div a[href="{target}.html"]')).to_have_count(1)
    expect(page.locator('footer a[href="testing.html"]')).to_have_count(1)
    page.locator('nav a[href="testing.html"]').click()
    expect(page.locator("h1")).to_contain_text("Quality")

@pytest.mark.parametrize("name", PAGES)
def test_language_title_and_footer(bloom, name):
    bloom.open(name)
    page = bloom.page
    title = page.title()
    page.locator(".footer-language").click()
    expect(page.locator("html")).to_have_attribute("lang", "ro")
    assert page.title() == page.locator("title").get_attribute("data-ro")
    page.reload()
    expect(page.locator("html")).to_have_attribute("lang", "ro")
    bloom.switch_language()
    assert page.title() == title

@pytest.mark.parametrize("name", PAGES)
def test_no_javascript(browser, base_url, name):
    context = browser.new_context(java_script_enabled=False)
    try:
        page = context.new_page()
        BloomPage(page, base_url).open(name)
        expect(page.locator("main")).to_be_visible()
        expect(page.locator("#language")).to_be_hidden()
        expect(page.locator('nav a[href="testing.html"]')).to_be_visible()
    finally:
        context.close()

@pytest.mark.parametrize("name", PAGES)
def test_no_runtime_errors(bloom, name):
    errors = []
    bloom.page.on("pageerror", lambda error: errors.append(str(error)))
    bloom.open(name)
    bloom.switch_language()
    bloom.switch_language()
    assert not errors

@pytest.mark.parametrize("name,selector", [
    ("about", 'main a[href="testing.html"]'),
    ("portfolio", 'main a[href="testing.html"]'),
    ("case-studies", 'main a[href="testing.html"]'),
    ("contact", 'main a[href="portfolio.html"]'),
    ("contact", 'main a[href="collection.html"]'),
])
def test_primary_journeys(bloom, name, selector):
    bloom.open(name)
    link = bloom.page.locator(selector).first
    expect(link).to_be_visible()
    target = link.get_attribute("href")
    link.click()
    expect(bloom.page.locator("main")).to_be_visible()
    assert bloom.page.url.split("?")[0].rstrip("/").endswith((target, target.removesuffix(".html")))

def test_quality_report(bloom):
    bloom.open("testing")
    report = bloom.page.locator(".qa-report")
    expect(report).to_be_visible()
    expect(report).to_contain_text("33/33")
    expect(report).to_contain_text("Historical baseline")
    expect(report.locator(".report-check")).to_have_count(4)
    bloom.switch_language()
    expect(report).to_contain_text("Raport de calitate")

@pytest.mark.parametrize("name", PAGES)
@pytest.mark.parametrize("width", [375, 1440])
def test_page_evidence(bloom, name, width):
    bloom.page.set_viewport_size({"width": width, "height": 900})
    bloom.open(name)
    out = Path("reports/screenshots")
    out.mkdir(parents=True, exist_ok=True)
    for lang in ["en", "ro"]:
        bloom.page.screenshot(path=str(out / f"{name}-{width}-{lang}.png"), full_page=True)
        bloom.switch_language()
