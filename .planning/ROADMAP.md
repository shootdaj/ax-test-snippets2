# Roadmap: Code Snippet Manager

**Created:** 2026-03-10
**Phases:** 3
**Depth:** Standard

## Overview

| # | Phase | Goal | Requirements | Success Criteria |
|---|-------|------|--------------|------------------|
| 1 | Foundation & Core CRUD | Flask app on Vercel with basic snippet CRUD and shareable URLs | SNIP-01 to SNIP-05, SNIP-09 | 5 |
| 2 | Frontend, Multi-file, Collections | Dark-themed UI with syntax highlighting, multi-file snippets, collections, and polished UX | SNIP-06 to SNIP-08, COLL-01 to COLL-04, FEND-01 to FEND-06 | 5 |
| 3 | Search, Social, Versioning & Stats | Full-text search, forking, starring, versioning, and language statistics | VERS-01 to VERS-03, SOCL-01 to SOCL-04, SRCH-01 to SRCH-04 | 5 |

---

## Phase 1: Foundation & Core CRUD

**Goal:** Set up Flask app skeleton deployed on Vercel, implement in-memory storage with basic CRUD operations for snippets, and enable shareable slug URLs.

**Requirements:** SNIP-01, SNIP-02, SNIP-03, SNIP-04, SNIP-05, SNIP-09

**Success Criteria:**
1. Flask app deploys successfully on Vercel via `api/index.py`
2. User can create a snippet with title, code, language, tags, and visibility
3. User can view, edit, and delete snippets
4. Snippets are accessible via slug URLs (e.g., `/snippet/my-hello-world-abc123`)
5. API returns proper JSON responses with correct HTTP status codes

---

## Phase 2: Frontend, Multi-file & Collections

**Goal:** Build the dark-themed frontend with syntax highlighting, implement multi-file snippet support with file tabs, create collections with sidebar navigation, and deliver a polished responsive masonry grid UX.

**Requirements:** SNIP-06, SNIP-07, SNIP-08, COLL-01, COLL-02, COLL-03, COLL-04, FEND-01, FEND-02, FEND-03, FEND-04, FEND-05, FEND-06

**Success Criteria:**
1. Dark code theme applied consistently with syntax-highlighted code blocks (Prism.js)
2. Snippets display in a responsive masonry grid with card layout
3. Multi-file snippets show file tabs, user can switch between files
4. Collections sidebar allows creating collections and browsing snippets within them
5. Copy-to-clipboard works, tag chips are clickable, code editor has line numbers

---

## Phase 3: Search, Social, Versioning & Stats

**Goal:** Add full-text search with filtering, implement forking and starring, automatic versioning with history, and a language statistics dashboard.

**Requirements:** VERS-01, VERS-02, VERS-03, SOCL-01, SOCL-02, SOCL-03, SOCL-04, SRCH-01, SRCH-02, SRCH-03, SRCH-04

**Success Criteria:**
1. Search returns matching snippets by title, code content, or tags with highlighted previews
2. User can star/unstar snippets and see star counts
3. User can fork a snippet, forked copy shows "forked from" attribution
4. Editing a snippet creates a new version; user can browse and view past versions
5. Language statistics dashboard shows distribution of snippets by language

---

*Roadmap created: 2026-03-10*
