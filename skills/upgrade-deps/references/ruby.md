# Ruby

- List: `bundle outdated --only-explicit`. Exits nonzero when any.
- Update: edit the requirement in `Gemfile`, then `bundle update <gem> --conservative`. `bundle update` never changes `Gemfile`.
- Lockfile check: `BUNDLE_FROZEN=true bundle install`.
- Keep the `PLATFORMS` and `BUNDLED WITH` lines in `Gemfile.lock` unless upgrading them on purpose.
- `*.gemspec` runtime dependencies are ranges for consumers: widen them, e.g. `">= 6.1", "< 9"`.
- Constraints: `git:` and `path:` sources, `required_ruby_version`, `.ruby-version`, `cooldown` in Bundler config.
