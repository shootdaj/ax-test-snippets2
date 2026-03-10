# Features Research: Code Snippet Manager

## Table Stakes (must have or users leave)
- **Create/Read/Update/Delete snippets** — core CRUD
- **Syntax highlighting** — developers expect colored code
- **Copy to clipboard** — one-click code copying
- **Language detection/selection** — per-snippet language
- **Search** — find snippets by title, content, tags
- **Shareable URLs** — public links to snippets
- **Dark theme** — developers overwhelmingly prefer dark mode

## Differentiators (competitive advantage)
- **Multi-file snippets** — like GitHub Gists, multiple files per snippet
- **Collections** — organize snippets into groups
- **Forking** — copy and modify others' snippets
- **Versioning** — edit history for snippets
- **Stars/favorites** — bookmark interesting snippets
- **Language statistics** — dashboard showing language distribution
- **Tag system** — flexible categorization beyond collections
- **Masonry grid layout** — visual browsing experience
- **Code editor with line numbers** — better editing experience

## Anti-features (things to NOT build)
- **Real-time collaboration** — complexity explosion, not core value
- **User accounts/auth** — unnecessary for v1 demo
- **File upload** — paste/type is sufficient
- **Execution/REPL** — security nightmare, out of scope
- **Comments/discussions** — social features not core to snippet management
- **Embed widgets** — defer to v2

## Feature Dependencies
- Multi-file snippets depends on basic CRUD
- Forking depends on read access to other snippets
- Versioning depends on update operations
- Collections depends on basic snippet creation
- Search depends on snippets existing
- Stats depends on language data being captured
