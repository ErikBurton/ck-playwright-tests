from pages.home_page import HomePage


def test_navigation_exists(page, base_url):
    home = HomePage(page, base_url)
    home.load()

    assert home.nav.is_visible()
    assert home.nav.link_count() > 0


def test_navigation_links_have_hrefs(page, base_url):
    home = HomePage(page, base_url)
    home.load()

    hrefs = home.nav.get_all_hrefs()
    assert all(href is not None for href in hrefs)
