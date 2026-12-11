# Nova Self-Hosting

Goal: write the Nova interpreter **in Nova itself**.

## Current status

The self-hosted implementation has a lexer (`lexer.nv`), a parser (`parser.nv`), and an AST interpreter (`interpreter.nv`). The runner bundles those files temporarily and asks the Python bootstrap to execute them. The Nova-written interpreter then reads and runs the requested program.

This is a bootstrap milestone, not full self-hosting: Python still runs the interpreter written in Nova.

## Run

From the repository root:

```bash
python selfhost/run.py examples/hello.nv
```

The generated bundle lives in a temporary directory and is removed when the command exits.

## Next

The next milestone is to verify the bundled interpreter against the language examples, then continue until Nova can run its own interpreter without Python.

Eventually:

```bash
./nova your_program.nv
```