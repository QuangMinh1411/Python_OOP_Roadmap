# Report templates

Choose by actual project size and user request. Use real project-specific detail; omit irrelevant empty sections or label them N/A with a reason. Use Vietnamese by default.

## Compact report (default for small console projects)

Write `docs/reverse-engineering/PROJECT_ANALYSIS.md` with:

1. **Tổng quan** — purpose, project type, main use cases, analyzed scope/revision and source limitations.
2. **Technology Stack** — table: technology, role, declared version (if known), source evidence.
3. **Cấu trúc thư mục** — pruned tree and table: path, responsibility, key symbols.
4. **Kiến trúc & Entry Point** — actual architecture, initialization and termination; Mermaid component diagram and explanation.
5. **Module / Class / Interface** — table: symbol, responsibility, important methods, dependencies, source. Include class diagram if OOP is meaningful; distinguish is-a and has-a.
6. **Data Model & Persistence** — entities/fields and types, validation, storage, relationships, CRUD, source. ERD only when appropriate.
7. **Business Logic & Workflows** — per major feature: trigger, inputs, steps, decision branches, failure paths, outputs and source trace. Mermaid sequence or flowchart for each important flow; combine simple related flows where readable.
8. **Dependencies & Design Patterns** — direction and observed usage, evidence and trade-offs. Avoid unsupported pattern labels.
9. **Testing & Known Limitations** — actual tests observed and coverage gaps, unresolved behavior, technical debt and actionable recommendations (not applied).
10. **Cách đọc dự án** — ordered paths/symbols for a learner to inspect next; link to relevant sections and evidence.

For a tiny procedural program, use a shorter report; omit irrelevant class diagrams. Do not force service/repository layers or architecture patterns.

## Detailed report for multiple packages/services

Create only applicable files, linked from README.md:

```text
docs/reverse-engineering/
  README.md
  01-technology-and-structure.md
  02-architecture.md
  03-modules-and-classes.md
  04-data-model.md
  05-business-workflows.md
  06-dependencies-and-patterns.md
  07-testing-and-improvements.md
```

Keep Mermaid in the relevant Markdown files by default. If the user requests separately editable diagrams, place matching .mmd files under diagrams/ and avoid duplicating divergent versions. Include a scope/coverage statement and list unexamined subsystems in README.md.

## Evidence conventions

Example claim (illustrative; never copy these names unless present in the target):
- **Đã xác minh:** Menu invokes add_student — `app/menu.py:32-48`, `StudentService.add_student`.
- **Suy luận:** The class resembles a Repository because it persists objects and handles queries; this classification is analytical, not declared.
- **Chưa xác định:** The production database engine isn't specified by inspected files.

After every diagram, include a short evidence table when the graph is not self-evident:

| Quan hệ / bước | Bằng chứng | Trạng thái |
| --- | --- | --- |
| Menu → Service | relative path:line or symbol | Đã xác minh |

Prefer exact source-relative paths in backticks; use Markdown relative links where valid. No fabricated source line numbers. Describe dynamic or unresolved relationships as such.
