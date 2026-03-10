# Stack Research: Code Snippet Manager

## Recommended Stack (2025)

### Backend
- **Framework:** Flask 3.x — lightweight, perfect for API-first apps
- **Python:** 3.12+ — required by Vercel @vercel/python
- **WSGI:** Werkzeug (bundled with Flask)
- **Storage:** In-memory Python dicts/lists (per user spec)

### Frontend
- **Syntax Highlighting:** Prism.js 1.29+ — lighter than highlight.js, supports 300+ languages, themeable
- **Code Editor:** CodeMirror 6 or simple textarea with line numbers (CSS-only approach for simplicity)
- **CSS Layout:** CSS Grid + Flexbox for masonry-like layout
- **Icons:** Lucide Icons (lightweight SVG icon set)
- **No framework needed:** Vanilla JS sufficient for this scope

### Deployment
- **Platform:** Vercel with @vercel/python runtime
- **Entry point:** `api/index.py` — Flask app exported as WSGI handler
- **Config:** `vercel.json` for routing
- **Static files:** Served from `/static/` or CDN for JS libraries

### Key Libraries
| Library | Version | Purpose | Confidence |
|---------|---------|---------|------------|
| Flask | 3.x | Web framework | High |
| Prism.js | 1.29+ | Syntax highlighting (CDN) | High |
| uuid | stdlib | Unique IDs for snippets | High |
| datetime | stdlib | Timestamps | High |
| re | stdlib | Search/slug generation | High |

### What NOT to Use
- **Django** — Too heavy for this scope, Flask is ideal
- **FastAPI** — Async not needed, Vercel WSGI works better with Flask
- **SQLAlchemy/databases** — In-memory storage specified
- **React/Vue/Angular** — Overkill for this UI complexity, vanilla JS sufficient
- **highlight.js** — Prism.js is lighter and more themeable for dark themes

## Rationale
Flask on Vercel is the simplest path. The @vercel/python runtime handles WSGI natively. In-memory storage means zero infrastructure. Client-side Prism.js handles syntax highlighting without server-side dependencies.
