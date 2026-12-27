# .NET

- List: `dotnet package list --outdated`; before the .NET 10 SDK, `dotnet list package --outdated`. Exits 0 when deps are outdated.
- Update: `dotnet package update <package>@<version>` (.NET 10 SDK), else `dotnet add <project> package <package> --version <version>`.
- Central Package Management: edit `PackageVersion` in `Directory.Packages.props`, then `dotnet restore`.
- `packages.lock.json` present: `dotnet restore --force-evaluate` regenerates it; `dotnet restore --locked-mode` checks it.
- `Microsoft.Extensions.*`, `Microsoft.AspNetCore.*`, and `Microsoft.EntityFrameworkCore.*`: keep the major aligned with the target framework unless the repo already differs.
- Dropping a `TargetFramework` is consumer-facing.
- Constraints: exact ranges `[1.2.3]`, `VersionOverride`, `CentralPackageTransitivePinningEnabled`, `global.json`, sources in `nuget.config`.
