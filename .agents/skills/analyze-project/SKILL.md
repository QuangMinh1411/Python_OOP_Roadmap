---
name: analyze-project
description: Reverse-engineer and document an existing source-code project, its directory structure, architecture, entry points, technologies, modules, classes, data models, dependencies, and business workflows with verified source references and Mermaid diagrams. Use for codebase onboarding, understanding unfamiliar repositories, project structure analysis, architecture notes, UML, class and sequence diagrams, or requests such as phân tích cấu trúc dự án, đọc hiểu mã nguồn, sơ đồ luồng nghiệp vụ. Especially useful for Python and Java console projects; works with other languages too. Do not use for implementing features or refactoring unless analysis is separately requested.
---

# Analyze Project

Analyze actual implementation, not an idealized architecture. Default to Vietnamese prose with English technical terminology and identifiers preserved. Follow explicit user language, scope, file names, and output format.

## 1. Establish scope and guardrails

- Use the current repository root or the path given by the user. Read applicable project instructions. In a monorepo, identify applications, packages and chosen scope before diving in.
- Treat the source as read-only. Do not modify application code, configurations, dependency manifests, Git state, or install packages. Do not run app entry points, migrations, deployment scripts, or network requests merely to discover behavior.
- Read tracked files and relevant local source. Skip generated output, vendor directories, virtual environments, build artifacts, caches, binaries and secrets. Honor ignore rules, while checking relevant ignored configuration only when explicitly authorized. Never copy secret values into the report.
- Inspect git status when available; source may include uncommitted changes. Record the analyzed scope and revision without implying that the working tree matches HEAD.
- If project files are inaccessible, ask for the path or upload; do not fabricate a report.

## 2. Choose depth and inventory

- Default to a single compact Markdown report for a small console app or simple single-module project. Use a linked multi-document report for larger or explicitly detailed requests. For a focused question, analyze only the requested area and relevant dependencies.
- Inventory meaningful directories and files. Identify manifests, entry points, configuration examples, tests, documentation, schemas, migrations and persistence formats. Use rg, git ls-files or equivalent available read-only tools; do not dump irrelevant dependencies.
- Verify language, runtime, build tooling, frameworks and external libraries from code/manifests; distinguish declared dependencies from observed usage. Identify the build or launch commands from evidence, not guesses. Consult [references/language-guide.md](references/language-guide.md) for Python, Java and other project types.

## 3. Reverse-engineer the implemented design

- Trace the application entry point to initialization, control flow, main components and shutdown or error exits where relevant.
- Derive component boundaries and responsibilities from imports, calls, constructors, interfaces and implementations. Explain direction of dependency and the role of important files. Describe the actual architecture; label terms such as MVC, layered architecture, Repository or Strategy only where evidence supports them.
- Identify important classes, functions, interfaces, methods, attributes, models, inheritance, implementations, mixins, composition, aggregation and dependency. Separate explicitly retained object references from transient uses. For Python multi-inheritance, explain MRO only where it affects behavior.
- Identify persisted and in-memory data, validation, CRUD, file I/O or database access, transaction boundaries and relationships. Do not invent databases, tables or cardinalities. Mark ERD as not applicable when there is no meaningful persistent relational model.
- Trace representative main use cases from entry point or menu/route through validation, service/domain logic, persistence and output. Include relevant branches, failures and tests. For large repositories, select representative workflows, state omissions and offer targeted follow-up.
- Identify risks and maintainability issues based on evidence, keeping recommendations separate from findings; do not perform changes.

## 4. Evidence and optional tooling

- Ground important claims and every substantive diagram relationship in real relative paths plus line ranges or exact symbol names (e.g. `src/main.py:12-40 — main()`). If line numbers cannot be confirmed, use verified symbols and paths instead.
- Label claims as **Đã xác minh**, **Suy luận**, or **Chưa xác định** when ambiguity matters. A static call graph is not a runtime trace; dynamic dispatch, reflection, dependency injection, generated code, and external systems may be unresolved.
- Use optional already-installed tools only when they improve coverage. Prefer native source inspection for small projects. See [references/tooling.md](references/tooling.md) for Floorplan, Codebase Map, Graphify, GitNexus, Archify, Pyreverse and code2flow integration. Do not assume these tools exist or require them.

## 5. Generate deliverables

- Read [references/report-template.md](references/report-template.md) for compact and detailed report structures. Default to `docs/reverse-engineering/PROJECT_ANALYSIS.md`; for a detailed report, use `docs/reverse-engineering/README.md` as an index plus linked topic files. Create only needed diagrams and files. Honor an alternate destination or no-write request. If writing isn't possible, provide the report in chat and disclose that.
- Render Mermaid fenced blocks in Markdown. Use [references/mermaid-guide.md](references/mermaid-guide.md) for syntax and diagram selection. Default to architecture/component flowchart, class diagram for substantial OOP, and sequence or activity-style flowchart for key workflows. Add ERD and dependency graph if meaningful. Prefer readable diagrams with distinct scopes rather than one giant chart.
- Use optional HTML output (Archify/Floorplan or installed alternatives) only on user request or if it materially improves navigation and is allowed. Keep Markdown as the portable reference.
- Do not overwrite a pre-existing non-generated report without explicit permission; choose a new file or propose an update. Never alter unrelated files.

## 6. Verify and deliver

- Recheck identifiers, paths, arrows, role labels, workflow order and known exceptions against source. Check Mermaid syntax with an available local validator if feasible without installing software; otherwise manually review and disclose no render validation. Verify all output files and relative links exist.
- Compare the report against requested scope. Mark missing information and what could not be verified, including test/runtime behavior if not run. Confirm only intended documentation was changed, when Git information is available.
- Summarize the main findings, output paths, coverage and limitations. Do not claim full code coverage after sampling.
