---
name: create-scaffold-project
description: "Scaffolds a working starter for a stated purpose and stack, with code quality enforced from the first commit."
disable-model-invocation: true
---

# Create a scaffold project

Deliver a starter the user can build on immediately: it runs, does one real thing for its purpose, and rejects bad code from the first commit.

```text
Request: Rust MCP server with rmcp and mise
Result:  rmcp server exposing one example tool, a test that calls it, mise-pinned
         toolchain and tasks, `mise run check` enforced by a pre-commit hook and CI
```

Work clean-room: never search, read, or copy from the user's other projects, local or remote (including their GitHub repositories), even to infer preferences, and pass this rule to any subagent. Use only the request, applicable instructions, the destination (plus its monorepo when adding a member), official generators, and public documentation.

## 1. Scaffold

1. Identify the destination, project kind, languages, frameworks, runtimes, and package managers from the request and destination. In the destination, inspect applicable instructions, manifests, lockfiles, and existing checks. Ask only when a missing choice changes what to create and has no clear default.
2. Find the currently recommended generator in the official docs, not from memory; prefer the framework's own. If none exists, follow the documented starter layout.
3. Install only the prerequisites the generator needs. Check its template and flags against its CLI help, then run it non-interactively with every choice passed as a flag.
4. Preserve user files. If the generator needs an empty directory, generate in a temporary directory with the intended project name and merge only compatible files. Avoid duplicate lockfiles.
5. Keep the conventional layout. Replace demo code with the smallest working example of the project's purpose, plus a test of its behavior.
6. Install dependencies. Inspect the generated manifests, versions, scripts, and configuration to see which checks already run.
7. Outside an existing repository, run `git init`. Ensure `.gitignore` covers build output, dependencies, and local secrets. Leave files uncommitted and create no remote.

## 2. Research checks

Search the web on every run for official docs matching the generated versions, then maintained tools and common settings in reputable ecosystem guides. Default to strict checks in all five areas, even for a minimal starter, unless the user or workspace says otherwise.

| Area | Failures to catch |
| --- | --- |
| Types and correctness | Unsafe operations, implicit conversions, ignored results, error paths, avoidable allocations, release-only behavior |
| Complexity and maintainability | Nesting, function length, argument count, complex types, idioms, missing docs, spelling |
| Style | Formatting and sorting of imports, source, manifests, configuration |
| Tests | Empty discovery, timeouts, coverage, build modes |
| Debt | Duplicated code, placeholders, unused code and dependencies, dependency sources |

Adapt the failures to the stack. For each, find what still passes, gets skipped, or only warns under the effective defaults, and which stricter preset, opt-in rule, or tool closes the gap.

Thresholds: use the request's or workspace's value, else the tool's or preset's documented default. With neither, report the finding as advisory; don't invent a number.

Keep source links for decisions. If web access fails, use local documentation and disclose which choices are unverified.

## 3. Enforce

- Prefer targeted rules over conflicting blanket presets.
- Pin tool versions through native lockfiles or toolchain settings.
- Cover first-party packages, targets, and tests. Exclude generated output and vendored sources. In an existing workspace, leave unrelated packages unchanged.
- Expose one verify command, through native scripts or the task runner, that runs all checks, tests, and builds and exits nonzero on any enforced finding. Keep automatic fixes in a separate command.
- Run that same command from:
  - a Git pre-commit hook, using the stack's usual hook manager or the task runner;
  - a CI workflow with the pinned tool versions, on pushes to the default branch and on pull requests. Use the destination's CI host, else GitHub Actions.
- Extend existing hooks and CI instead of adding parallel ones.
- Document setup (including hook installation), run, verify, and fix commands in the README's development section.

## 4. Prove

1. Run the verify command from the documented directory. Confirm it uses the pinned versions, finds the expected targets, tests, and source files, and leaves excluded files untouched.
2. Fix findings in the source, without suppressions or weaker settings.
3. In a disposable copy, introduce one violation at a time so an earlier failure can't mask a later check. Cover each area, prioritizing opt-in rules, empty test runs, and checks that normally only warn:

   ```text
   Violation: `.unwrap()` in src/main.rs
   Run:       mise run check
   Expect:    nonzero exit, "used `unwrap()` on a `Result` value"
   ```

4. There, also confirm the hook blocks a commit containing a violation. Validate the CI workflow with a linter; report it as not run until pushed.
5. Close the gaps found in one pass, prove those additions, and rerun the verify command on the clean project. Report what remains; don't start another research round.

## 5. Report

Give the location, generator, commands, results, and source links, then coverage for all five areas:

```markdown
| Area | Enforced by | Proven with | Advisory, unsupported, or not run |
| --- | --- | --- | --- |
| Types and correctness | clippy `unwrap_used` | `.unwrap()` → exit 1 | none |
| Tests | cargo-nextest | failing test, empty run | coverage: no documented threshold |
```
