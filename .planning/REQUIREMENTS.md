# Requirements: Code Snippet Manager

**Defined:** 2026-03-10
**Core Value:** Developers can quickly save, find, and share code snippets with syntax highlighting and organization tools

## v1 Requirements

### Snippets

- [ ] **SNIP-01**: User can create a snippet with title, code, language, and tags
- [ ] **SNIP-02**: User can view a snippet with syntax-highlighted code
- [ ] **SNIP-03**: User can edit an existing snippet's title, code, language, and tags
- [ ] **SNIP-04**: User can delete a snippet
- [ ] **SNIP-05**: User can set snippet visibility (public or private)
- [ ] **SNIP-06**: User can add multiple files to a single snippet
- [ ] **SNIP-07**: User can switch between files in a multi-file snippet using tabs
- [ ] **SNIP-08**: User can copy snippet code to clipboard with one click
- [ ] **SNIP-09**: User can view snippet via a shareable slug URL

### Versioning

- [ ] **VERS-01**: System automatically saves a new version when snippet is updated
- [ ] **VERS-02**: User can view version history for a snippet
- [ ] **VERS-03**: User can view a specific past version of a snippet

### Social

- [ ] **SOCL-01**: User can star/favorite a snippet
- [ ] **SOCL-02**: User can unstar a snippet
- [ ] **SOCL-03**: User can fork another snippet to create their own copy
- [ ] **SOCL-04**: Forked snippet shows attribution to original

### Collections

- [ ] **COLL-01**: User can create a named collection
- [ ] **COLL-02**: User can add snippets to a collection
- [ ] **COLL-03**: User can remove snippets from a collection
- [ ] **COLL-04**: User can browse snippets within a collection via sidebar

### Search & Discovery

- [ ] **SRCH-01**: User can search snippets by title, code content, or tags
- [ ] **SRCH-02**: Search results display with syntax highlighting preview
- [ ] **SRCH-03**: User can filter snippets by language
- [ ] **SRCH-04**: User can view language usage statistics dashboard

### Frontend & UX

- [ ] **FEND-01**: App uses a dark code theme throughout
- [ ] **FEND-02**: Snippet cards display in a responsive masonry grid layout
- [ ] **FEND-03**: Code editor includes line numbers for editing
- [ ] **FEND-04**: Tags display as clickable chips
- [ ] **FEND-05**: Collection sidebar for navigation
- [ ] **FEND-06**: Responsive layout works on mobile and desktop

## v2 Requirements

### Collaboration
- **COLLAB-01**: User can comment on snippets
- **COLLAB-02**: Real-time collaborative editing

### Persistence
- **PERSIST-01**: Database-backed storage (PostgreSQL)
- **PERSIST-02**: User accounts and authentication

### Embed
- **EMBED-01**: Embeddable snippet widget for external sites
- **EMBED-02**: API key authentication for programmatic access

## Out of Scope

| Feature | Reason |
|---------|--------|
| User authentication | In-memory storage, no persistence needed for v1 |
| Real-time collaboration | High complexity, not core value |
| File upload | Paste/type is sufficient |
| Code execution/REPL | Security risk, out of scope |
| Mobile native app | Web-first |
| Database persistence | In-memory per spec |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| SNIP-01 | Phase 1 | Pending |
| SNIP-02 | Phase 1 | Pending |
| SNIP-03 | Phase 1 | Pending |
| SNIP-04 | Phase 1 | Pending |
| SNIP-05 | Phase 1 | Pending |
| SNIP-06 | Phase 2 | Pending |
| SNIP-07 | Phase 2 | Pending |
| SNIP-08 | Phase 2 | Pending |
| SNIP-09 | Phase 1 | Pending |
| VERS-01 | Phase 3 | Pending |
| VERS-02 | Phase 3 | Pending |
| VERS-03 | Phase 3 | Pending |
| SOCL-01 | Phase 3 | Pending |
| SOCL-02 | Phase 3 | Pending |
| SOCL-03 | Phase 3 | Pending |
| SOCL-04 | Phase 3 | Pending |
| COLL-01 | Phase 2 | Pending |
| COLL-02 | Phase 2 | Pending |
| COLL-03 | Phase 2 | Pending |
| COLL-04 | Phase 2 | Pending |
| SRCH-01 | Phase 3 | Pending |
| SRCH-02 | Phase 3 | Pending |
| SRCH-03 | Phase 3 | Pending |
| SRCH-04 | Phase 3 | Pending |
| FEND-01 | Phase 2 | Pending |
| FEND-02 | Phase 2 | Pending |
| FEND-03 | Phase 2 | Pending |
| FEND-04 | Phase 2 | Pending |
| FEND-05 | Phase 2 | Pending |
| FEND-06 | Phase 2 | Pending |

**Coverage:**
- v1 requirements: 30 total
- Mapped to phases: 30
- Unmapped: 0

---
*Requirements defined: 2026-03-10*
*Last updated: 2026-03-10 after initial definition*
