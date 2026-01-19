class NavigationComponent:
    def __init__(self, page):
        self.page = page
        self.links = page.locator("nav a")

    def link_count(self):
        return self.links.count()

    def get_all_hrefs(self):
        hrefs = []
        for i in range(self.links.count()):
            hrefs.append(self.links.nth(i).get_attribute("href"))
        return hrefs

    def is_visible(self):
        return self.page.locator("nav").is_visible()
