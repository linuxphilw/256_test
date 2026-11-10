import pytest
from pathlib import Path
import sys

current_dir = Path(__file__).resolve().parent
# Find the parent directory of the tests folder
parent_dir = current_dir.parent
# Insert that path into the beginning of the system path
sys.path.insert(0, str(parent_dir))
from main_books import app


@pytest.fixture(scope="session")
def client():
# Import your actual Flask app factory
    app.config.update({"TESTING": True})
    with app.test_client() as test_client:
        yield test_client
