class BloomPage:
    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url.rstrip("/")
    def open(self, name):
        response = self.page.goto(f"{self.base_url}/{name}.html")
        assert response and response.ok
    def switch_language(self):
        self.page.locator("#language").click()
