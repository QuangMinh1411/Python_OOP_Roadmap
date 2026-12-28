# Language-specific discovery

These are search starting points, not a prescribed project structure. Use only items present in the source.

## Python (especially console)

- Inspect pyproject.toml, requirements*.txt, setup.cfg/setup.py, lock files and entry_points/console scripts. Read manifests as data; never execute setup.py for discovery.
- Find modules containing `if __name__ == "__main__"`, __main__.py, main(), CLI parsers, input() loops, and menu dispatch. Follow actual call order and exceptions.
- Identify local imports, package boundaries, classes, dataclasses, protocols, abstract classes, mixins, multiple inheritance and super(). Use declared base order and C3 MRO where relevant; flag metaclass or runtime modifications.
- Inspect dictionaries, lists, domain objects, CSV/JSON/files, sqlite/ORM models, validators and tests. Do not interpret type hints alone as runtime validation.
- Optional Pyreverse for class/package graph and code2flow for estimated call graph.

## Java (especially console)

- Inspect pom.xml, build.gradle(.kts), settings.gradle(.kts), gradle/libs.versions.toml and module-info.java if present. Identify JDK/source compatibility from manifest or explicit docs.
- Find `public static void main(String[] args)` (and supported alternative entry points), CLI/menu loops, Scanner or BufferedReader, controllers, services, entities, repositories and DAO classes as actually present.
- Trace package imports, constructors, fields, extends, implements, interfaces and overrides. Distinguish overload resolution, interface dispatch, generics and static calls. Mark runtime reflection/DI uncertainty.
- Inspect object models, collections, serialization, JDBC/ORM annotations, migrations, tests, and error handling. Do not assume Spring or database usage from package naming.
- If compiled classes already exist and jdeps is available, it may supplement package/module dependencies; it does not generate a complete UML class or call diagram. Do not build the project solely for analysis without authorization.

## Other ecosystems

- JS/TS: package.json scripts, workspace manifests, module imports, routing, API calls, services, types, ORM/schema and tests.
- Go: go.mod, main packages, interfaces, handlers, goroutines, persistence and tests.
- C#/.NET: solution and project files, Program/Main, DI registration, controllers, entities, persistence and tests.
- Multi-service projects: inspect deployment/config templates, interfaces, routes, event contracts and migrations; do not assume live deployment status.
