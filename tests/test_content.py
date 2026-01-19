from pages.home_page import HomePage


def test_band_section_exists(page, base_url):
    home = HomePage(page, base_url)
    home.load()

    assert home.band_section_is_visible()


def test_media_embeds_exist(page, base_url):
    home = HomePage(page, base_url)
    home.load()

    assert home.has_media_embeds()
