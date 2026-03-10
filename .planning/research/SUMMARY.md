# Research Summary: Code Snippet Manager

## Stack Decision
**Python/Flask + Vanilla JS + Prism.js on Vercel**

Flask 3.x provides the lightweight API layer. Jinja2 templates render HTML server-side. Prism.js handles syntax highlighting client-side. In-memory Python dicts provide zero-config storage. Vercel @vercel/python runtime handles deployment.

## Table Stakes Features
- CRUD snippets with syntax highlighting
- Copy to clipboard
- Language selection
- Search
- Shareable URLs
- Dark theme

## Differentiators (included in v1)
- Multi-file snippets (like GitHub Gists)
- Collections and tags
- Forking and versioning
- Stars/favorites
- Language statistics
- Masonry grid layout

## Architecture Pattern
Monolithic Flask app serving both API (JSON) and pages (HTML). Single `api/index.py` entry point for Vercel. In-memory storage with seed data. Client-side rendering for syntax highlighting.

## Key Risks
1. **In-memory data loss on cold start** — Mitigate with seed data
2. **Vercel routing** — Get vercel.json right from day 1
3. **XSS via code content** — Use Jinja2 auto-escaping + Prism.js
4. **Masonry layout support** — Use CSS columns, not CSS Grid masonry

## Build Order Recommendation
1. Flask skeleton + Vercel config (foundation)
2. In-memory storage + CRUD API (backend)
3. Frontend templates + dark theme + syntax highlighting
4. Multi-file snippets + collections + search + tags
5. Forking + versioning + stars + stats
