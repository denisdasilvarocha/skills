# create-scaffold-project

Create a starter project that runs, does one real thing, and rejects bad code from the first commit.

## Usage

Runs only when you invoke it. Name the purpose and the stack:

```text
/create-scaffold-project <purpose and stack>
```

## Examples

```text
/create-scaffold-project Rust MCP server with rmcp and mise
/create-scaffold-project REST API for bookmarks with FastAPI and uv
```

The first one gives you:

```text
- rmcp server with one example tool, and a test that calls it
- toolchain and tasks pinned with mise
- `mise run check`, enforced by a pre-commit hook and CI
```

It uses the official generator where one exists and adds strict checks for types, complexity, style, tests and debt. It then breaks a copy of the project on purpose to prove the checks catch it.

Files stay uncommitted, and it creates no remote.

## More

Full instructions: [SKILL.md](SKILL.md)
