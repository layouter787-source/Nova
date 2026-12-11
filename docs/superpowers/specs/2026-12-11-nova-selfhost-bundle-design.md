# Nova self-hosting bootstrap bundle design

- Date: 2026-12-11
- Status: awaiting approval
- Branch: codex/nova-selfhost-bundle

## Intent

Make the existing Nova-written lexer, parser, and interpreter usable together on a sample `.nv` program through the Python bootstrap. This is a bootstrap milestone: the Python interpreter still executes the Nova-written interpreter.

## Goals

- Provide one command that accepts a Nova source file.
- Combine `selfhost/lexer.nv`, `selfhost/parser.nv`, and `selfhost/interpreter.nv` in dependency order, then append a small Nova driver that reads the requested source and calls `interpret(src)`.
- Keep the generated bundle temporary and out of version control.
- Use only the Python standard library and existing Nova syntax.

## Non-goals

- Add `import` to the Python bootstrap.
- Change Nova syntax, the Rust implementation, or the semantics of the self-hosted interpreter.
- Claim full self-hosting: the Python bootstrap remains the host runtime.
- Add a package manager or compiler backend.

## Approaches

1. **Run imported modules with the Rust interpreter.** Smallest change, but it does not exercise the Python bootstrap path in the self-hosting roadmap.
2. **Bundle the Nova modules and run the bundle with the Python bootstrap.** Selected. It preserves the current language subset and directly advances the documented bootstrap path without adding language features.
3. **Add `import` to the Python bootstrap.** Cleaner module loading, but expands the bootstrap language and duplicates import behavior already present in Rust.

## Design

Add `selfhost/run.py`. It resolves the target program path, reads the three self-hosted modules from its own repository, concatenates them in lexer/parser/interpreter order, and appends a driver that uses `read_file` on the target's absolute path before calling `interpret`. It writes this generated source into a temporary directory, invokes `interpreter/nova.py` with that bundle, and returns the bootstrap process exit code. The command is run from the repository root so existing relative paths in Nova examples behave consistently.

Update `selfhost/README.md` and `selfhost/ROADMAP.md` with the command and an accurate status: the modules exist, and this step wires them together; running the combined interpreter is not full self-hosting.

## Constraints and risks

- The Python bootstrap supports only the syntax subset used by the three Nova modules; those files already document that constraint.
- The target path must be quoted as a Nova string literal so spaces and quote characters do not corrupt the generated driver.
- The bundler must not overwrite source files or leave a generated bundle behind.
- This workflow depends on Python being available; Rust remains an independent implementation.

## Implementation boundary

Only the bundler and the two self-hosting documentation files change. Any discovered incompatibility in the existing self-hosted code is reported separately before broadening the scope.