from .base_page import BasePage
from .navigation_component import NavigationComponent


class HomePage(BasePage):
    def __init__(self, page, base_url):
        super().__init__(page)
        self.base_url = base_url
        self.nav = NavigationComponent(page)

        # REAL visible content
        self.brand_heading = page.locator(
            "#about h2.section-heading"
        )

        self.tagline = page.get_by_text(
            "California’s Premier WAR Tribute Band", exact=False
        )

        self.band_section = page.locator("#band")
        self.iframes = page.locator("iframe")

    def load(self):
        self.goto(self.base_url)

    def hero_is_visible(self):
        return self.brand_heading.is_visible()

    def band_section_is_visible(self):
        return self.band_section.is_visible()

    def has_media_embeds(self):
        return self.iframes.count() >= 1
