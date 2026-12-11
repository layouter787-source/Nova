# Nova Self-Hosting Bootstrap Bundle Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Run the Nova-written lexer, parser, and interpreter together through the existing Python bootstrap on a selected `.nv` source file.

**Architecture:** Add a standard-library Python command that reads the three self-hosted Nova modules in dependency order, appends a Nova driver calling `interpret(src)`, writes the bundle under a temporary directory, and invokes `interpreter/nova.py`. Update the self-hosting docs to describe the command and distinguish bootstrap execution from full self-hosting.

**Tech Stack:** Python standard library; Nova v0.5.1 Python bootstrap; existing Nova source modules.

**Spec:** `docs/superpowers/specs/2026-12-11-nova-selfhost-bundle-design.md`

## Global Constraints

- Keep the generated bundle temporary and out of version control.
- Do not add `import` to the Python bootstrap.
- Do not change Nova syntax, the Rust implementation, or self-host interpreter semantics.
- Do not describe this milestone as full self-hosting; Python remains the host runtime.
- Add no dependencies.

## Review Focus

- Target paths with spaces or quotes must be encoded as valid Nova string literals.
- Relative target paths must resolve from the caller's working directory.
- Missing or extra CLI arguments must produce a concise usage message.
- A nonexistent target must fail without leaving generated files behind.
- The bootstrap process exit code and output must be preserved.

---

### Task 1: Add the self-host bundle runner — implemented, not executed

**Files:**
- Create: `selfhost/run.py`

**Interfaces:**
- CLI: `python selfhost/run.py <program.nv>` from the repository root.
- Consumes: `selfhost/lexer.nv`, `selfhost/parser.nv`, `selfhost/interpreter.nv`, and `interpreter/nova.py`.
- Produces: the selected program's output and the Python bootstrap's exit code.

- [x] Implement argument validation for exactly one target path; print `Usage: python selfhost/run.py <program.nv>` and return nonzero otherwise.
- [x] Resolve the target path against the caller's working directory and serialize it with `json.dumps` for a Nova string literal.
- [x] Concatenate lexer, parser, interpreter, then a driver that sets `src = read_file(<absolute target path>)` and calls `interpret(src)`.
- [x] Write the bundle inside `tempfile.TemporaryDirectory()` and invoke the bootstrap with `subprocess.run`, setting `cwd` to the repository root and forwarding the bootstrap return code.

### Task 2: Document the command and accurate status — implemented

**Files:**
- Modify: `selfhost/README.md`
- Modify: `selfhost/ROADMAP.md`

**Interfaces:**
- Document the same CLI from Task 1.

- [x] Replace the obsolete command that passes two files to the Python interpreter with `python selfhost/run.py examples/hello.nv`.
- [x] Explain that the Python bootstrap executes the Nova-written interpreter and that this is not yet full self-hosting.
- [x] Mark the lexer and parser as implemented, and show that the integration runner is the current milestone.

## Execution note

The runtime command was not run in this session. The roadmap keeps compatibility verification as the next milestone.

## Final review

- Fresh read-only review: ready for the stated scope; no Critical or Important findings.
- Minor deferred: paths containing control characters encoded as `\\b`, `\\f`, or `\\uXXXX` are not fully decoded by the current Nova lexer. Ordinary spaces and quotes are handled.
- Runtime command was not executed; compatibility verification remains pending.
