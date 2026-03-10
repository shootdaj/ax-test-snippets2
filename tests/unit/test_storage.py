"""Unit tests for storage and utility functions."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app import _generate_slug, _validate_snippet_data, _now, snippets


class TestGenerateSlug:
    """Tests for slug generation."""

    def test_generate_slug_from_title(self):
        slug = _generate_slug("Hello World")
        assert slug.startswith("hello-world-")
        assert len(slug) > len("hello-world-")

    def test_generate_slug_strips_special_chars(self):
        slug = _generate_slug("My C++ Snippet!")
        assert "+" not in slug
        assert "!" not in slug

    def test_generate_slug_handles_empty_title(self):
        slug = _generate_slug("")
        assert slug.startswith("snippet-")

    def test_generate_slug_unique(self):
        slug1 = _generate_slug("Test")
        slug2 = _generate_slug("Test")
        assert slug1 != slug2


class TestValidateSnippetData:
    """Tests for snippet validation."""

    def test_validate_valid_single_code(self):
        valid, error = _validate_snippet_data({"title": "Test", "code": "print('hi')"})
        assert valid is True
        assert error == ""

    def test_validate_valid_multi_file(self):
        valid, error = _validate_snippet_data({
            "title": "Test",
            "files": [{"name": "main.py", "code": "pass", "language": "python"}]
        })
        assert valid is True

    def test_validate_missing_title(self):
        valid, error = _validate_snippet_data({"code": "print('hi')"})
        assert valid is False
        assert "Title" in error

    def test_validate_empty_title(self):
        valid, error = _validate_snippet_data({"title": "  ", "code": "print('hi')"})
        assert valid is False

    def test_validate_missing_code_and_files(self):
        valid, error = _validate_snippet_data({"title": "Test"})
        assert valid is False
        assert "code" in error.lower() or "files" in error.lower()

    def test_validate_empty_files_list(self):
        valid, error = _validate_snippet_data({"title": "Test", "files": []})
        assert valid is False

    def test_validate_none_data(self):
        valid, error = _validate_snippet_data(None)
        assert valid is False

    def test_validate_file_without_code(self):
        valid, error = _validate_snippet_data({
            "title": "Test",
            "files": [{"name": "main.py", "language": "python"}]
        })
        assert valid is False


class TestNow:
    """Tests for timestamp generation."""

    def test_now_returns_iso_string(self):
        ts = _now()
        assert "T" in ts
        assert ":" in ts
