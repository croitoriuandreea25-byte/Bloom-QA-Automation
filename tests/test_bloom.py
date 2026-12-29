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
