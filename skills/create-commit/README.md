# create-commit

Turn all your changes into small, focused [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) and push them.

## Usage

The agent loads it by itself before its first commit or push. To start it yourself:

```text
/create-commit
```

## Examples

```text
/create-commit
commit and push my changes
```

A mixed working tree becomes one commit per logical change:

```text
refactor(auth): extract token parser
feat(auth): reject expired tokens
docs: describe token expiry
```

Files that look like secrets, such as `.env` or `*.pem`, stay uncommitted and are named in the report.

> [!WARNING]
> It commits every change, untracked files included, and pushes without asking, also on `main`. While preparing a pull request, it commits only what belongs to the PR and leaves the push to that workflow.

## More

Full instructions: [SKILL.md](SKILL.md)
