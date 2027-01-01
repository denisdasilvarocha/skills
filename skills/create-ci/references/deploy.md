# Deploy and Publish

Keep this in its own workflow or job, so that only it gets secrets and write permissions. Trigger it from the default branch, a tag, or a release, never from a PR.

```yaml
name: Deploy

on:
  push:
    branches: [main]

permissions: {}

concurrency:
  group: deploy-production
  queue: max

jobs:
  deploy:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    environment: production
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@v7
        with:
          persist-credentials: false
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/deploy
          aws-region: eu-west-1
      - run: ./scripts/deploy.sh
```

- Never `cancel-in-progress` on a deploy. `queue: max` runs every deploy in order. Only the latest version has to ship → omit `queue`; a newer run then replaces the waiting one.
- OIDC (`id-token: write`) instead of stored cloud keys. Limit the cloud role to this repo and environment. Setting it up in the cloud account is the user's step: list it in the report.
- npm and PyPI: trusted publishing, also through `id-token: write`, with no token.
- GitHub Container Registry: `packages: write` and `docker/login-action` with `${{ github.token }}`.
- No dependency cache in a job that publishes, so a poisoned cache can't reach a release: `package-manager-cache: false` in `setup-node`, which otherwise caches npm by itself.
