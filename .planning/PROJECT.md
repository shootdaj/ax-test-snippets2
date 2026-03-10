# ax-test-snippets2 — Code Snippet Manager

## What This Is

A web-based code snippet manager where developers can create, organize, share, and discover code snippets. Built with Python/Flask backend and a dark-themed frontend with syntax highlighting, deployed on Vercel with in-memory storage.

## Core Value

Developers can quickly save, find, and share code snippets with syntax highlighting and organization tools — making code reuse effortless.

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] CRUD operations for code snippets (title, code, language, tags, visibility)
- [ ] Multi-file snippets (multiple code files per snippet)
- [ ] Collections to group related snippets
- [ ] Full-text search across snippets
- [ ] Forking snippets from other users
- [ ] Versioning for snippet history
- [ ] Shareable slugs for public snippets
- [ ] Language statistics dashboard
- [ ] Star/favorite snippets
- [ ] Dark code theme UI
- [ ] Syntax-highlighted code display
- [ ] Card layout for snippet browsing
- [ ] Code editor with line numbers
- [ ] File tabs for multi-file snippets
- [ ] Tag chips for categorization
- [ ] Collection sidebar navigation
- [ ] Search bar with results
- [ ] Copy-to-clipboard functionality
- [ ] Responsive masonry grid layout

### Out of Scope

- User authentication/accounts — using in-memory storage, no auth needed for v1
- Real-time collaboration — too complex for v1
- Database persistence — in-memory storage only
- Mobile native app — web-only

## Context

- **Stack:** Python/Flask for backend, HTML/CSS/JS for frontend
- **Storage:** In-memory (Python data structures — dicts/lists)
- **Deployment:** Vercel with @vercel/python runtime
- **Entry point:** `api/index.py` for Vercel serverless
- **No build step:** Plain HTML/CSS/JS frontend, no bundler needed
- **Syntax highlighting:** Use a client-side library (e.g., Prism.js or Highlight.js)

## Constraints

- **Stack:** Python/Flask — specified by project requirements
- **Deployment:** Vercel with @vercel/python — serverless constraints
- **Storage:** In-memory only — data resets on cold start (acceptable for demo/dogfood)
- **No auth:** No user accounts — all snippets are anonymous or single-user

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| In-memory storage | Simplicity, no database setup needed | -- Pending |
| Flask on Vercel | Serverless Python, easy deployment | -- Pending |
| Client-side syntax highlighting | Offload rendering to browser, reduce server work | -- Pending |
| No authentication | Simplify v1, focus on snippet management features | -- Pending |

---
*Last updated: 2026-03-10 after initialization*
