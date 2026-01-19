class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, url):
        self.page.goto(url)

    def title(self):
        return self.page.title()

    def is_text_visible(self, text):
        locator = self.page.get_by_text(text, exact=False)
        return locator.first.is_visible()
