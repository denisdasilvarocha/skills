---
name: oxc
description: "Use before the first `oxlint` or `oxfmt` command or config edit, migrations included, and for other Oxc tools such as the parser."
---

# Oxc

> The JavaScript Oxidation Compiler: parser, linter (Oxlint), formatter (Oxfmt), transformer, minifier, and resolver.

Read the linked pages relevant to the task before acting; they are the source of truth. If no page fits, check [llms.txt](https://oxc.rs/llms.txt) for newly added pages. If the relevant documentation is unavailable, say so rather than guessing version-specific behavior.

## Table of Contents

### Guide

- [What is Oxc?](https://oxc.rs/docs/guide/what-is-oxc.md)
- [Getting Started](https://oxc.rs/docs/guide/introduction.md)
- [Coding agents](https://oxc.rs/docs/guide/usage/coding-agents.md)
- [Oxlint & Oxfmt Compatibility](https://oxc.rs/compatibility.md)
- [Troubleshooting](https://oxc.rs/docs/guide/troubleshooting.md)
- [Projects using Oxc](https://oxc.rs/docs/guide/projects.md)
- [All Benchmarks](https://oxc.rs/docs/guide/benchmarks.md)

### Oxlint

- [Oxlint](https://oxc.rs/docs/guide/usage/linter.md)
- [Quickstart](https://oxc.rs/docs/guide/usage/linter/quickstart.md)
- [Migrate from ESLint](https://oxc.rs/docs/guide/usage/linter/migrate-from-eslint.md)
- [Configuration](https://oxc.rs/docs/guide/usage/linter/config.md)
- [Nested configuration files](https://oxc.rs/docs/guide/usage/linter/nested-config.md)
- [Ignore files](https://oxc.rs/docs/guide/usage/linter/ignore-files.md)
- [Inline ignore comments](https://oxc.rs/docs/guide/usage/linter/ignore-comments.md)
- [Automatic fixes](https://oxc.rs/docs/guide/usage/linter/automatic-fixes.md)
- [Built-in Plugins](https://oxc.rs/docs/guide/usage/linter/plugins.md)
- [JS Plugins](https://oxc.rs/docs/guide/usage/linter/js-plugins.md)
- [Writing JS Plugins](https://oxc.rs/docs/guide/usage/linter/writing-js-plugins.md)
- [Type-Aware Linting](https://oxc.rs/docs/guide/usage/linter/type-aware.md)
- [Multi-file analysis](https://oxc.rs/docs/guide/usage/linter/multi-file-analysis.md)
- [Output formats](https://oxc.rs/docs/guide/usage/linter/output-formats.md)
- [Setup editors](https://oxc.rs/docs/guide/usage/linter/editors.md)
- [Setup CI and other integrations](https://oxc.rs/docs/guide/usage/linter/ci.md)
- [Versioning policy](https://oxc.rs/docs/guide/usage/linter/versioning.md)

#### Oxlint Reference

- [Command-line Interface](https://oxc.rs/docs/guide/usage/linter/cli.md)
- [Config file reference](https://oxc.rs/docs/guide/usage/linter/config-file-reference.md)
- [LSP Options](https://oxc.rs/docs/guide/usage/linter/lsp-config-reference.md)
- [Rules](https://oxc.rs/docs/guide/usage/linter/rules.md)

#### Oxlint Rules

Each rule has its own page at `https://oxc.rs/docs/guide/usage/linter/rules/<plugin>/<rule>.md`, e.g. [eslint/no-console](https://oxc.rs/docs/guide/usage/linter/rules/eslint/no-console.md).

Plugin directories: `eslint`, `typescript`, `unicorn`, `react`, `react_perf`, `jsx_a11y`, `nextjs`, `import`, `jest`, `vitest`, `jsdoc`, `node`, `promise`, `vue`, `oxc`.

Find unknown rule names in the [Rules](https://oxc.rs/docs/guide/usage/linter/rules.md) list.

### Oxfmt

- [Oxfmt](https://oxc.rs/docs/guide/usage/formatter.md)
- [Quickstart](https://oxc.rs/docs/guide/usage/formatter/quickstart.md)
- [Migrate from Prettier](https://oxc.rs/docs/guide/usage/formatter/migrate-from-prettier.md)
- [Beyond Prettier](https://oxc.rs/docs/guide/usage/formatter/beyond-prettier.md)
- [Configuration](https://oxc.rs/docs/guide/usage/formatter/config.md)
- [Language support](https://oxc.rs/docs/guide/usage/formatter/language-support.md)
- [Sorting](https://oxc.rs/docs/guide/usage/formatter/sorting.md)
- [Embedded Formatting](https://oxc.rs/docs/guide/usage/formatter/embedded-formatting.md)
- [Ignore files](https://oxc.rs/docs/guide/usage/formatter/ignore-files.md)
- [Inline ignore comments](https://oxc.rs/docs/guide/usage/formatter/ignore-comments.md)
- [Unsupported features](https://oxc.rs/docs/guide/usage/formatter/unsupported-features.md)
- [Setup editors](https://oxc.rs/docs/guide/usage/formatter/editors.md)
- [Setup CI and other integrations](https://oxc.rs/docs/guide/usage/formatter/ci.md)

#### Oxfmt Reference

- [Command-line Interface](https://oxc.rs/docs/guide/usage/formatter/cli.md)
- [Configuration file reference](https://oxc.rs/docs/guide/usage/formatter/config-file-reference.md)

### Parser, Resolver, and Runtime

- [Parser](https://oxc.rs/docs/guide/usage/parser.md)
- [Resolver](https://oxc.rs/docs/guide/usage/resolver.md)
- [Type Checker](https://oxc.rs/docs/guide/usage/typechecker.md)
- [TypeScript Runner](https://oxc.rs/docs/guide/usage/oxc-node.md)

### Transformer

- [Transformer](https://oxc.rs/docs/guide/usage/transformer.md)
- [TypeScript](https://oxc.rs/docs/guide/usage/transformer/typescript.md)
- [JSX](https://oxc.rs/docs/guide/usage/transformer/jsx.md)
- [Syntax Lowering](https://oxc.rs/docs/guide/usage/transformer/lowering.md)
- [Built-in Plugins](https://oxc.rs/docs/guide/usage/transformer/plugins.md)
- [Global Variable Replacement](https://oxc.rs/docs/guide/usage/transformer/global-variable-replacement.md)
- [Isolated Declarations Emit](https://oxc.rs/docs/guide/usage/transformer/isolated-declarations.md)
- [React Compiler](https://oxc.rs/docs/guide/usage/transformer/react-compiler.md)

### Minifier

- [Minifier](https://oxc.rs/docs/guide/usage/minifier.md)
- [Dead Code Elimination](https://oxc.rs/docs/guide/usage/minifier/dead-code-elimination.md)
- [Syntax Normalization](https://oxc.rs/docs/guide/usage/minifier/syntax-normalization.md)
- [Mangling](https://oxc.rs/docs/guide/usage/minifier/mangling.md)
- [Code Generation](https://oxc.rs/docs/guide/usage/minifier/codegen.md)
- [FAQ](https://oxc.rs/docs/guide/usage/minifier/faq.md)

### Contribute

- [Introduction](https://oxc.rs/docs/contribute/introduction.md)
- [Getting Started](https://oxc.rs/docs/contribute/development.md)
- [PR Rules and Policies](https://oxc.rs/docs/contribute/rules.md)
- [Debugging](https://oxc.rs/docs/contribute/debugging.md)
- [Profiling](https://oxc.rs/docs/contribute/profiling.md)
- [Linter](https://oxc.rs/docs/contribute/linter.md)
- [Adding Linter Rules](https://oxc.rs/docs/contribute/linter/adding-rules.md)
- [Formatter](https://oxc.rs/docs/contribute/formatter.md)
- [Parser](https://oxc.rs/docs/contribute/parser.md)
- [AST](https://oxc.rs/docs/contribute/parser/ast.md)
- [Transformer](https://oxc.rs/docs/contribute/transformer.md)
- [Minifier](https://oxc.rs/docs/contribute/minifier.md)
- [Resolver](https://oxc.rs/docs/contribute/resolver.md)
- [Language Server](https://oxc.rs/docs/contribute/language_server.md)
- [VS Code Extension](https://oxc.rs/docs/contribute/vscode.md)
- [Security Policy](https://oxc.rs/docs/contribute/security.md)

### Learn

- [Terminology](https://oxc.rs/docs/learn/terminology.md)
- [Performance](https://oxc.rs/docs/learn/performance.md)
- [References](https://oxc.rs/docs/learn/references.md)

#### Architecture

- [Parser](https://oxc.rs/docs/learn/architecture/parser.md)
- [Linter](https://oxc.rs/docs/learn/architecture/linter.md)
- [AST Tools](https://oxc.rs/docs/learn/architecture/ast-tools.md)
- [Test Infrastructure](https://oxc.rs/docs/learn/architecture/test.md)

#### ECMAScript

- [Specification](https://oxc.rs/docs/learn/ecmascript/spec.md)
- [Grammar](https://oxc.rs/docs/learn/ecmascript/grammar.md)

#### Write a JavaScript Parser in Rust

- [Introduction](https://oxc.rs/docs/learn/parser_in_rust/intro.md)
- [Lexer](https://oxc.rs/docs/learn/parser_in_rust/lexer.md)
- [Parser](https://oxc.rs/docs/learn/parser_in_rust/parser.md)
- [Abstract Syntax Tree](https://oxc.rs/docs/learn/parser_in_rust/ast.md)
- [Dealing with Errors](https://oxc.rs/docs/learn/parser_in_rust/errors.md)
- [Semantic Analysis](https://oxc.rs/docs/learn/parser_in_rust/semantic_analysis.md)
