# JVM

## Maven

- List: `mvn versions:display-dependency-updates`, `versions:display-property-updates`, `versions:display-plugin-updates`, `versions:display-parent-updates`. Drop alpha, beta, milestone, and RC versions the output still shows.
- Update: `mvn versions:use-latest-versions -Dincludes=<groupId>:<artifactId> -DgenerateBackupPoms=false`. Version in a property or BOM → change it there.
- Unused or undeclared: `mvn dependency:analyze`. It misses reflection and runtime-only use.
- No lockfile.
- Constraints: `<dependencyManagement>`, `<exclusions>`, enforcer rules, the versions plugin's `rulesUri` and ignored versions.

## Gradle

- No built-in outdated command. Use the project's `dependencyUpdates` task if configured; else read each artifact's `maven-metadata.xml` in the declared repositories. Don't add a plugin only for the survey.
- Update versions where declared: `gradle/libs.versions.toml`, `gradle.properties`, or the build script. Wrapper: `./gradlew wrapper --gradle-version <version>`, run twice.
- Lockfiles (`gradle.lockfile`): `./gradlew dependencies --write-locks`, per project.
- `gradle/verification-metadata.xml`: `./gradlew --write-verification-metadata sha256 <build tasks>`. It adds entries without checking them: review the diff. Never switch verification off.
- Check Kotlin, Android Gradle Plugin, Gradle, and JDK versions against their official compatibility tables; move them together.
- Constraints: `strictly`, `constraints`, `force`, `resolutionStrategy`, `platform(...)`.
