# PHP

- List: `composer outdated --direct`. Exits nonzero only with `--strict`.
- Update: `composer require <vendor/package>:^<major> -W`, plus `--dev` for `require-dev`. `composer update` stays inside constraints.
- Lockfile check: `composer validate`, then `composer install`.
- `composer bump` raises lower bounds: never in a library.
- Libraries: widen `require` ranges, e.g. `^6.4 || ^7.0` → `^6.4 || ^7.0 || ^8.0`.
- Constraints: `config.platform.php` (caps every target), `conflict`, `replace`, inline aliases, `repositories` forks, `config.policy.cooldown`, `extra.patches`.
