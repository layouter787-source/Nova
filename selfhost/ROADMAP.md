# Roadmap to Self-Hosting Nova

## Phase 0 — Bootstrap
- [x] Python bootstrap interpreter (`interpreter/nova.py`, v0.5.1)

## Phase 1 — Language features used by the bootstrap
- [x] `read_file(path)`
- [x] `len`
- [x] List indexing (`list[index]`)
- [x] `append`, `split`, `join`
- [x] `str`, `int`, `float`, `type`
- [x] Parentheses and expression precedence
- [ ] String interpolation (nice to have)

## Phase 2 — Interpreter written in Nova
- [x] Lexer (`selfhost/lexer.nv`): source to tokens
- [x] Parser (`selfhost/parser.nv`): tokens to AST
- [x] AST interpreter (`selfhost/interpreter.nv`): `interpret(src)`
- [x] Temporary bundle runner (`python selfhost/run.py <program.nv>`)
- [ ] Verify the bundled interpreter against the language examples (current milestone)
- [ ] Grow feature coverage

## Phase 3 — Self-host
- [ ] Nova can run its own interpreter without the Python bootstrap

## Phase 4 — Beyond
- [ ] Native or bytecode backend
- [ ] Standard library
- [ ] Package system

---

We move step by step.