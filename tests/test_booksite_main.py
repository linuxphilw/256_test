# as we are using uv run pytest  as long as conftest.py is in the same folder, it will load automatically
def test_homepage_title(browser, base_url):
    browser.get('http://localhost:5000/')
    assert "Phils Book Lovers App" in browser.title