# Go

- List direct deps:

  ```bash
  go list -m -u -f '{{if and .Update (not .Indirect) (not .Main)}}{{.Path}} {{.Version}} -> {{.Update.Version}}{{end}}' all
  ```

- New majors never show there: `v2+` is a separate module path. Probe upward until it fails: `go list -m example.com/mod/v3@latest`.
- Same major: `go get <module>@latest`. New major: `go get example.com/mod/v3@latest`, then change every import path to `/v3`.
- Then `go mod tidy`; check with `go mod tidy -diff`. In a `go.work` repo, run `go get` and `go mod tidy` in each module, then `go work sync`.
- `go get` can raise the `go` and `toolchain` lines in `go.mod`: diff them. A higher `go` line is consumer-facing for a library.
- `vendor/` present → `go mod vendor` after tidy.
- Tools: `tool` lines in `go.mod`, or blank imports in `tools.go`.
- Constraints: `replace`, `exclude`, comments in `go.mod`.
