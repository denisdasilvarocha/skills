# Example README

Filled-in example for a CLI. Adapt sections to the project; drop any with nothing real to say.

~~~markdown
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/banner-light.svg">
    <img alt="mdconv: convert Markdown to anything" src=".github/assets/banner-light.svg" width="100%">
  </picture>
</p>

# mdconv

Convert Markdown to PDF, HTML, and DOCX from the terminal.

[![CI](https://img.shields.io/github/actions/workflow/status/acme/mdconv/ci.yml?branch=main)](https://github.com/acme/mdconv/actions/workflows/ci.yml)
[![npm](https://img.shields.io/npm/v/mdconv)](https://www.npmjs.com/package/mdconv)
[![License](https://img.shields.io/github/license/acme/mdconv)](LICENSE)

## Quick start

```sh
npx mdconv notes.md --to pdf
```

```text
✔ notes.md → notes.pdf (2 pages, 41 KB)
```

## Features

- PDF, HTML, DOCX output
- Watch mode rebuilds on save
- Custom CSS themes

## Install

```sh
npm install --global mdconv
```

<details>
<summary>Homebrew</summary>

```sh
brew install acme/tap/mdconv
```

</details>

## Usage

```sh
mdconv README.md --to html --theme dark
mdconv docs/ --to pdf --watch
```

> [!TIP]
> Pass `-` as the input to read from stdin: `cat notes.md | mdconv - --to pdf`.

## Configuration

| Option | Default | Description |
| --- | --- | --- |
| `--to` | `html` | Output format: `pdf`, `html`, `docx` |
| `--theme` | `light` | CSS theme name or path |
| `MDCONV_CACHE` | `~/.cache/mdconv` | Cache directory (env var) |

## Development

```sh
git clone https://github.com/acme/mdconv.git
cd mdconv
npm install
npm test
npm run lint
```

> [!IMPORTANT]
> PDF tests need Chromium: `npx playwright install chromium`.

## Contributing

Issues and pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
~~~
