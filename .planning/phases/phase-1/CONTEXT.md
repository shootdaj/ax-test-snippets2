# Phase 1: Foundation & Core CRUD

## Goal
Set up Flask app skeleton deployed on Vercel, implement in-memory storage with basic CRUD operations for snippets, and enable shareable slug URLs.

## Requirements
- SNIP-01: User can create a snippet with title, code, language, and tags
- SNIP-02: User can view a snippet with syntax-highlighted code
- SNIP-03: User can edit an existing snippet's title, code, language, and tags
- SNIP-04: User can delete a snippet
- SNIP-05: User can set snippet visibility (public or private)
- SNIP-09: User can view snippet via a shareable slug URL

## Approach
1. Create Flask app with in-memory storage
2. Implement REST API endpoints for CRUD
3. Create basic HTML templates with Jinja2 for viewing snippets
4. Generate shareable slugs from title + random suffix
5. Add seed data for demo purposes
6. Configure Vercel deployment

## Testing Requirements (AX)

All new functionality in this phase MUST include:
- **Unit tests** for all new functions/methods (mock external deps)
- **Integration tests** for all new API endpoints, DB operations, and service integrations
- **Scenario tests** for all new user-facing workflows

Test naming: `Test<Component>_<Behavior>[_<Condition>]`
Reference: TEST_GUIDE.md for requirement mapping, .claude/ax/references/testing-pyramid.md for methodology
