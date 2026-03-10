"""Scenario tests for full snippet workflows."""
import json
import pytest

pytestmark = pytest.mark.scenario


class TestCreateAndViewSnippet:
    """Full workflow: create, view, edit, delete a snippet."""

    def test_full_snippet_lifecycle(self, client):
        # 1. Create a snippet
        create_resp = client.post('/api/snippets',
            data=json.dumps({
                "title": "Lifecycle Test",
                "code": "def hello(): pass",
                "language": "python",
                "tags": ["test"],
                "visibility": "public"
            }),
            content_type='application/json')
        assert create_resp.status_code == 201
        snippet = create_resp.get_json()
        snippet_id = snippet['id']
        slug = snippet['slug']

        # 2. Verify it appears in the list
        list_resp = client.get('/api/snippets')
        assert any(s['id'] == snippet_id for s in list_resp.get_json())

        # 3. View by slug
        slug_resp = client.get(f'/api/snippets/by-slug/{slug}')
        assert slug_resp.status_code == 200
        assert slug_resp.get_json()['title'] == "Lifecycle Test"

        # 4. Edit the snippet
        edit_resp = client.put(f'/api/snippets/{snippet_id}',
            data=json.dumps({"title": "Updated Lifecycle", "code": "def updated(): pass"}),
            content_type='application/json')
        assert edit_resp.status_code == 200
        assert edit_resp.get_json()['title'] == "Updated Lifecycle"
        assert len(edit_resp.get_json()['versions']) == 1

        # 5. Delete the snippet
        del_resp = client.delete(f'/api/snippets/{snippet_id}')
        assert del_resp.status_code == 200

        # 6. Verify it's gone
        get_resp = client.get(f'/api/snippets/{snippet_id}')
        assert get_resp.status_code == 404

    def test_view_snippet_page_via_slug(self, client):
        """Test that the HTML page renders for a snippet."""
        create_resp = client.post('/api/snippets',
            data=json.dumps({
                "title": "Page Test",
                "code": "console.log('hi')",
                "language": "javascript"
            }),
            content_type='application/json')
        slug = create_resp.get_json()['slug']

        page_resp = client.get(f'/snippet/{slug}')
        assert page_resp.status_code == 200
        html = page_resp.data.decode()
        assert "Page Test" in html
        assert "console.log" in html

    def test_home_page_shows_snippets(self, client):
        """Test that the home page lists snippets."""
        resp = client.get('/')
        assert resp.status_code == 200
        html = resp.data.decode()
        assert "SnipStash" in html
        # Seed data should be visible
        assert "Hello World" in html

    def test_private_snippet_not_on_home(self, client):
        """Private snippets should not appear on home page."""
        client.post('/api/snippets',
            data=json.dumps({
                "title": "TopSecret",
                "code": "classified",
                "visibility": "private"
            }),
            content_type='application/json')

        resp = client.get('/')
        html = resp.data.decode()
        assert "TopSecret" not in html
