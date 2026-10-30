# as we are using uv run pytest  as long as conftest.py.bak is in the same folder, it will load automatically
"""
def test_homepage_title(browser, base_url):
    browser.get(f"{base_url}/")
    assert "Phils Book Lovers App" in browser.title
"""



def test_homepage_returns_success(client):
    response = client.get("/")

    assert response.status_code == 200


def test_homepage_title_contains_site_name(client):
    response = client.get("/")

    assert b"<title>Phils Book Lovers App</title>" in response.data
