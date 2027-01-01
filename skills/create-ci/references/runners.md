# Runners and Costs

Prices per minute on private repos, checked 2027-01-01. Quoting a cost → confirm at https://docs.github.com/en/billing/reference/actions-runner-pricing first.

| Runner                  | Label              | Price  | vs Linux x64 |
| ----------------------- | ------------------ | ------ | ------------ |
| Linux, 1 core           | `ubuntu-slim`      | $0.002 | 0.33x        |
| Linux arm64, 2 cores    | `ubuntu-24.04-arm` | $0.005 | 0.83x        |
| Linux x64, 2 cores      | `ubuntu-24.04`     | $0.006 | 1x           |
| Windows, 2 cores        | `windows-2025`     | $0.010 | 1.67x        |
| macOS, 3 or 4 cores     | `macos-26`         | $0.062 | 10.3x        |

- Each job rounds up to a full minute.
- arm64 is the cheapest full runner: use it when dependencies and the deploy target allow it.
- macOS and Windows only for what Linux can't test.

## Larger Runners

Cheaper only when the job gets fast enough, so measure first:

| Linux x64 | Price  | Cheaper below        |
| --------- | ------ | -------------------- |
| 4 cores   | $0.012 | 50% of 2-core time   |
| 8 cores   | $0.022 | 27% of 2-core time   |
| 16 cores  | $0.042 | 14% of 2-core time   |

They need a Team or Enterprise Cloud plan and are billed on public repos too.

## Self-Hosted

For steady, heavy use or special hardware. GitHub charges nothing for them; the user runs the machines. Never on public repos: a fork's PR could run code on them.
