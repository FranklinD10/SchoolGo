"""Smoke tests for the SchoolGo Flask app.

They verify the app imports cleanly with the pinned dependency set and that
its home route responds. They also give the CI pytest step something to
collect (pytest exits 5 when it finds no tests).
"""

import os

os.environ.setdefault("OPENAI_API_KEY", "ci-dummy-key")

import app  # pylint: disable=wrong-import-position


def test_app_imports():
    """The Flask app module imports without errors."""
    assert app.app is not None


def test_home_route_returns_200():
    """GET / renders the home page."""
    client = app.app.test_client()
    response = client.get("/")
    assert response.status_code == 200

