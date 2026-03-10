"""Shared test fixtures."""
import sys
import os
import pytest

# Ensure app is importable
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app as flask_app, snippets, _seed_data


@pytest.fixture
def app():
    """Create a test Flask app."""
    flask_app.config['TESTING'] = True
    yield flask_app


@pytest.fixture
def client(app):
    """Create a test client."""
    return app.test_client()


@pytest.fixture(autouse=True)
def reset_storage():
    """Reset in-memory storage before each test."""
    snippets.clear()
    _seed_data()
    yield
    snippets.clear()
