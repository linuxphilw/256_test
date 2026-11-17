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
    # assert "<title>Phils Book Lovers App</title>" in response.text

def test_byauthor_list(client):
    response = client.get("/byauthor")
    assert "<option value=\"None\">Choose an author</option>" in response.text

def test_books_by_author(client):
    payload = {'choose_author': 5}
    response = client.post("/byauthor", data=payload)

    assert response.status_code == 200
    assert "Including Marine Plants" in response.text

def test_book_info(client):
    response = client.get('/bookinfo/82')
    assert "The Mad Scientist&#39;s" in response.text

def test_register_user(client):
    response = client.get('/auth/register')
    assert '<input id="csrf_token" name="csrf_token" type="hidden"' in response.text

def test_login_form(client):
    response = client.get('/auth/login')
    assert '<label for="user_name">' in response.text