"""Integration tests for API endpoints."""
import json
import pytest

pytestmark = pytest.mark.integration


class TestSnippetCRUD:
    """Tests for snippet CRUD API."""

    def test_create_snippet_with_code(self, client):
        resp = client.post('/api/snippets',
            data=json.dumps({
                "title": "My Test",
                "code": "print('hello')",
                "language": "python",
                "tags": ["python", "test"],
                "visibility": "public"
            }),
            content_type='application/json')
        assert resp.status_code == 201
        data = resp.get_json()
        assert data['title'] == "My Test"
        assert data['slug'] is not None
        assert len(data['files']) == 1
        assert data['files'][0]['code'] == "print('hello')"
        assert data['visibility'] == 'public'

    def test_create_snippet_with_files(self, client):
        resp = client.post('/api/snippets',
            data=json.dumps({
                "title": "Multi File",
                "files": [
                    {"name": "a.py", "code": "pass", "language": "python"},
                    {"name": "b.js", "code": "//hi", "language": "javascript"},
                ],
            }),
            content_type='application/json')
        assert resp.status_code == 201
        data = resp.get_json()
        assert len(data['files']) == 2

    def test_create_snippet_missing_title(self, client):
        resp = client.post('/api/snippets',
            data=json.dumps({"code": "pass"}),
            content_type='application/json')
        assert resp.status_code == 400

    def test_list_snippets(self, client):
        resp = client.get('/api/snippets')
        assert resp.status_code == 200
        data = resp.get_json()
        assert isinstance(data, list)
        assert len(data) >= 3  # seed data

    def test_get_snippet_by_id(self, client):
        # First create one
        create = client.post('/api/snippets',
            data=json.dumps({"title": "GetMe", "code": "x=1"}),
            content_type='application/json')
        snippet_id = create.get_json()['id']

        resp = client.get(f'/api/snippets/{snippet_id}')
        assert resp.status_code == 200
        assert resp.get_json()['title'] == "GetMe"

    def test_get_snippet_not_found(self, client):
        resp = client.get('/api/snippets/nonexistent-id')
        assert resp.status_code == 404

    def test_update_snippet(self, client):
        create = client.post('/api/snippets',
            data=json.dumps({"title": "Original", "code": "v1"}),
            content_type='application/json')
        snippet_id = create.get_json()['id']

        resp = client.put(f'/api/snippets/{snippet_id}',
            data=json.dumps({"title": "Updated", "code": "v2"}),
            content_type='application/json')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['title'] == "Updated"
        assert data['files'][0]['code'] == "v2"
        # Should have saved a version
        assert len(data['versions']) == 1

    def test_update_snippet_not_found(self, client):
        resp = client.put('/api/snippets/bad-id',
            data=json.dumps({"title": "X"}),
            content_type='application/json')
        assert resp.status_code == 404

    def test_delete_snippet(self, client):
        create = client.post('/api/snippets',
            data=json.dumps({"title": "ToDelete", "code": "bye"}),
            content_type='application/json')
        snippet_id = create.get_json()['id']

        resp = client.delete(f'/api/snippets/{snippet_id}')
        assert resp.status_code == 200

        # Verify it's gone
        resp2 = client.get(f'/api/snippets/{snippet_id}')
        assert resp2.status_code == 404

    def test_delete_snippet_not_found(self, client):
        resp = client.delete('/api/snippets/bad-id')
        assert resp.status_code == 404

    def test_get_snippet_by_slug(self, client):
        create = client.post('/api/snippets',
            data=json.dumps({"title": "Slug Test", "code": "x"}),
            content_type='application/json')
        slug = create.get_json()['slug']

        resp = client.get(f'/api/snippets/by-slug/{slug}')
        assert resp.status_code == 200
        assert resp.get_json()['title'] == "Slug Test"

    def test_get_snippet_by_slug_not_found(self, client):
        resp = client.get('/api/snippets/by-slug/nonexistent-slug')
        assert resp.status_code == 404


class TestVisibility:
    """Tests for snippet visibility."""

    def test_private_snippet_not_in_list(self, client):
        client.post('/api/snippets',
            data=json.dumps({"title": "Private", "code": "secret", "visibility": "private"}),
            content_type='application/json')

        resp = client.get('/api/snippets')
        titles = [s['title'] for s in resp.get_json()]
        assert "Private" not in titles

    def test_private_snippet_accessible_by_id(self, client):
        create = client.post('/api/snippets',
            data=json.dumps({"title": "Private", "code": "secret", "visibility": "private"}),
            content_type='application/json')
        snippet_id = create.get_json()['id']

        resp = client.get(f'/api/snippets/{snippet_id}')
        assert resp.status_code == 200


class TestHealthCheck:
    """Tests for health endpoint."""

    def test_health(self, client):
        resp = client.get('/health')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['status'] == 'ok'
        assert 'snippets_count' in data
