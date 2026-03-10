# Pitfalls Research: Code Snippet Manager

## Critical Pitfalls

### 1. Vercel Cold Start + In-Memory Data Loss
- **Warning signs:** Data disappears after periods of inactivity
- **Prevention:** Accept this as a known limitation. Seed with example data on each cold start. Document that data is ephemeral.
- **Phase impact:** Phase 1 (scaffold) — must initialize seed data in app startup

### 2. Vercel Route Configuration
- **Warning signs:** 404 errors, routes not matching, static files not served
- **Prevention:** vercel.json must route ALL requests to the Flask handler. Flask serves both API and HTML. Static files go through Flask's static file handling or a separate route.
- **Phase impact:** Phase 1 (scaffold) — get routing right from day 1

### 3. WSGI vs ASGI on Vercel
- **Warning signs:** Import errors, handler not found
- **Prevention:** Use `from api.index import app` pattern. Export the Flask app directly — Vercel's Python runtime expects a WSGI app variable.
- **Phase impact:** Phase 1 (scaffold)

### 4. Large Code Payloads
- **Warning signs:** Slow page loads, truncated code
- **Prevention:** Set reasonable limits on code size (e.g., 100KB per file). Paginate snippet listings. Lazy-load code content.
- **Phase impact:** Phase 2 (CRUD) — implement size limits early

### 5. XSS via Code Content
- **Warning signs:** User-submitted code executing in the browser
- **Prevention:** Always HTML-escape code content before rendering. Prism.js expects pre-escaped text. Use Jinja2's auto-escaping.
- **Phase impact:** Phase 2-3 (CRUD + frontend) — escape from the start

### 6. Slug Collisions
- **Warning signs:** Different snippets sharing the same URL
- **Prevention:** Generate slugs from title + random suffix. Check for uniqueness before storing.
- **Phase impact:** Phase 2 (CRUD)

### 7. Search Performance with In-Memory
- **Warning signs:** Slow search on large datasets
- **Prevention:** Simple substring matching is fine for in-memory. Don't over-engineer with full-text search libraries.
- **Phase impact:** Phase 4 (search)

### 8. CSS Masonry Layout Browser Support
- **Warning signs:** Layout breaks in some browsers
- **Prevention:** Use CSS columns or a JS-based approach rather than CSS Grid masonry (not widely supported yet). CSS columns with `break-inside: avoid` works everywhere.
- **Phase impact:** Phase 3 (frontend)
