from pages.home_page import HomePage


def test_homepage_loads(page, base_url):
    home = HomePage(page, base_url)
    home.load()

    assert home.title() == "Cisco Kid"
    assert home.hero_is_visible()
