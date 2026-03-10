# Architecture Research: Code Snippet Manager

## System Components

### 1. API Layer (Flask)
- REST API endpoints for all CRUD operations
- Route handlers for HTML page rendering
- Request validation and error handling
- Serves both API JSON and HTML pages

### 2. Storage Layer (In-Memory)
- Python dict keyed by snippet ID (UUID)
- Collections dict keyed by collection ID
- Tags index (tag -> list of snippet IDs)
- Search index (simple full-text on title + code + tags)

### 3. Frontend Layer (HTML/CSS/JS)
- Server-rendered HTML templates (Jinja2)
- Client-side Prism.js for syntax highlighting
- Vanilla JS for interactivity (search, copy, tabs)
- CSS Grid/Flexbox for responsive masonry layout

## Data Flow

```
User Browser
  ├── GET /                    → Browse snippets (HTML)
  ├── GET /snippet/<slug>      → View snippet (HTML)
  ├── POST /api/snippets       → Create snippet (JSON)
  ├── PUT /api/snippets/<id>   → Update snippet (JSON)
  ├── DELETE /api/snippets/<id>→ Delete snippet (JSON)
  ├── GET /api/search?q=...    → Search snippets (JSON)
  ├── POST /api/snippets/<id>/fork → Fork snippet (JSON)
  ├── POST /api/snippets/<id>/star → Star snippet (JSON)
  └── GET /api/stats           → Language stats (JSON)
```

## Data Models

### Snippet
```python
{
  "id": "uuid",
  "slug": "readable-slug",
  "title": "My Snippet",
  "files": [
    {"name": "main.py", "code": "...", "language": "python"}
  ],
  "tags": ["python", "flask"],
  "visibility": "public|private",
  "stars": 0,
  "forked_from": null,
  "versions": [...],
  "collection_id": null,
  "created_at": "ISO timestamp",
  "updated_at": "ISO timestamp"
}
```

### Collection
```python
{
  "id": "uuid",
  "name": "My Collection",
  "description": "...",
  "snippet_ids": [...],
  "created_at": "ISO timestamp"
}
```

## Suggested Build Order
1. Flask app skeleton + Vercel config
2. In-memory storage + basic CRUD API
3. HTML templates + basic frontend
4. Syntax highlighting + dark theme
5. Multi-file support + file tabs
6. Collections + sidebar
7. Search + tags
8. Forking + versioning + stars
9. Stats dashboard + masonry grid
