"""Code Snippet Manager — Flask Application."""
import uuid
import re
import random
import string
from datetime import datetime, timezone

from flask import Flask, request, jsonify, render_template, abort

app = Flask(__name__, static_folder='static', template_folder='templates')

# ---------------------------------------------------------------------------
# In-memory storage
# ---------------------------------------------------------------------------

snippets: dict[str, dict] = {}
collections: dict[str, dict] = {}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _generate_slug(title: str) -> str:
    """Generate a URL-friendly slug from title + random suffix."""
    base = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
    if not base:
        base = 'snippet'
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    slug = f"{base}-{suffix}"
    # Ensure uniqueness
    while any(s['slug'] == slug for s in snippets.values()):
        suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
        slug = f"{base}-{suffix}"
    return slug


def _validate_snippet_data(data: dict) -> tuple[bool, str]:
    """Validate snippet creation/update data. Returns (is_valid, error_message)."""
    if not data:
        return False, "Request body is required"
    if 'title' not in data or not data['title'].strip():
        return False, "Title is required"
    if 'files' in data:
        if not isinstance(data['files'], list) or len(data['files']) == 0:
            return False, "Files must be a non-empty list"
        for f in data['files']:
            if 'code' not in f:
                return False, "Each file must have a 'code' field"
    elif 'code' not in data:
        return False, "Either 'code' or 'files' is required"
    return True, ""


def _seed_data():
    """Seed some example snippets for demo purposes."""
    examples = [
        {
            "title": "Hello World in Python",
            "files": [{"name": "hello.py", "code": "print('Hello, World!')", "language": "python"}],
            "tags": ["python", "beginner"],
            "visibility": "public",
        },
        {
            "title": "Flask Quick Start",
            "files": [{"name": "app.py", "code": "from flask import Flask\n\napp = Flask(__name__)\n\n@app.route('/')\ndef hello():\n    return 'Hello, Flask!'", "language": "python"}],
            "tags": ["python", "flask", "web"],
            "visibility": "public",
        },
        {
            "title": "JavaScript Fetch Example",
            "files": [{"name": "fetch.js", "code": "async function fetchData(url) {\n  const response = await fetch(url);\n  const data = await response.json();\n  return data;\n}", "language": "javascript"}],
            "tags": ["javascript", "async", "api"],
            "visibility": "public",
        },
    ]
    for ex in examples:
        snippet_id = str(uuid.uuid4())
        slug = _generate_slug(ex["title"])
        snippets[snippet_id] = {
            "id": snippet_id,
            "slug": slug,
            "title": ex["title"],
            "files": ex["files"],
            "tags": ex.get("tags", []),
            "visibility": ex.get("visibility", "public"),
            "stars": 0,
            "starred_by": [],
            "forked_from": None,
            "versions": [],
            "collection_id": None,
            "created_at": _now(),
            "updated_at": _now(),
        }


# Seed data on startup
_seed_data()


# ---------------------------------------------------------------------------
# API Routes — JSON
# ---------------------------------------------------------------------------

@app.route('/api/snippets', methods=['GET'])
def api_list_snippets():
    """List all public snippets."""
    public = [s for s in snippets.values() if s['visibility'] == 'public']
    public.sort(key=lambda s: s['created_at'], reverse=True)
    return jsonify(public)


@app.route('/api/snippets', methods=['POST'])
def api_create_snippet():
    """Create a new snippet."""
    data = request.get_json(silent=True)
    valid, error = _validate_snippet_data(data)
    if not valid:
        return jsonify({"error": error}), 400

    snippet_id = str(uuid.uuid4())
    slug = _generate_slug(data['title'])

    # Support both single-code and multi-file formats
    if 'files' in data:
        files = data['files']
    else:
        files = [{
            "name": data.get('name', 'main'),
            "code": data['code'],
            "language": data.get('language', 'text'),
        }]

    snippet = {
        "id": snippet_id,
        "slug": slug,
        "title": data['title'].strip(),
        "files": files,
        "tags": data.get('tags', []),
        "visibility": data.get('visibility', 'public'),
        "stars": 0,
        "starred_by": [],
        "forked_from": None,
        "versions": [],
        "collection_id": None,
        "created_at": _now(),
        "updated_at": _now(),
    }
    snippets[snippet_id] = snippet
    return jsonify(snippet), 201


@app.route('/api/snippets/<snippet_id>', methods=['GET'])
def api_get_snippet(snippet_id: str):
    """Get a single snippet by ID."""
    snippet = snippets.get(snippet_id)
    if not snippet:
        return jsonify({"error": "Snippet not found"}), 404
    return jsonify(snippet)


@app.route('/api/snippets/<snippet_id>', methods=['PUT'])
def api_update_snippet(snippet_id: str):
    """Update an existing snippet."""
    snippet = snippets.get(snippet_id)
    if not snippet:
        return jsonify({"error": "Snippet not found"}), 404

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body is required"}), 400

    # Save current state as a version before updating
    version = {
        "version": len(snippet['versions']) + 1,
        "files": list(snippet['files']),
        "title": snippet['title'],
        "updated_at": snippet['updated_at'],
    }
    snippet['versions'].append(version)

    # Update fields
    if 'title' in data:
        snippet['title'] = data['title'].strip()
    if 'files' in data:
        snippet['files'] = data['files']
    elif 'code' in data:
        snippet['files'] = [{
            "name": data.get('name', snippet['files'][0]['name'] if snippet['files'] else 'main'),
            "code": data['code'],
            "language": data.get('language', snippet['files'][0]['language'] if snippet['files'] else 'text'),
        }]
    if 'tags' in data:
        snippet['tags'] = data['tags']
    if 'visibility' in data:
        snippet['visibility'] = data['visibility']

    snippet['updated_at'] = _now()
    return jsonify(snippet)


@app.route('/api/snippets/<snippet_id>', methods=['DELETE'])
def api_delete_snippet(snippet_id: str):
    """Delete a snippet."""
    if snippet_id not in snippets:
        return jsonify({"error": "Snippet not found"}), 404
    del snippets[snippet_id]
    return jsonify({"message": "Snippet deleted"}), 200


@app.route('/api/snippets/by-slug/<slug>', methods=['GET'])
def api_get_snippet_by_slug(slug: str):
    """Get a snippet by its slug."""
    for snippet in snippets.values():
        if snippet['slug'] == slug:
            return jsonify(snippet)
    return jsonify({"error": "Snippet not found"}), 404


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------

@app.route('/health')
def health():
    return jsonify({"status": "ok", "snippets_count": len(snippets)})


# ---------------------------------------------------------------------------
# HTML Routes — Pages
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    """Home page — list all public snippets."""
    public = [s for s in snippets.values() if s['visibility'] == 'public']
    public.sort(key=lambda s: s['created_at'], reverse=True)
    return render_template('index.html', snippets=public)


@app.route('/snippet/<slug>')
def view_snippet(slug: str):
    """View a single snippet by slug."""
    for snippet in snippets.values():
        if snippet['slug'] == slug:
            return render_template('snippet.html', snippet=snippet)
    abort(404)


@app.route('/new')
def new_snippet_page():
    """Page to create a new snippet."""
    return render_template('new.html')


@app.route('/edit/<snippet_id>')
def edit_snippet_page(snippet_id: str):
    """Page to edit an existing snippet."""
    snippet = snippets.get(snippet_id)
    if not snippet:
        abort(404)
    return render_template('edit.html', snippet=snippet)


# ---------------------------------------------------------------------------
# Run locally
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    app.run(debug=True, port=5000)
