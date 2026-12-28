# Description Sections

Examples to adapt. Pick sections by what the reviewer needs; leave out any with nothing real to say.

- [Small PR](#small-pr), complete example
- [Summary](#summary), [Changes](#changes), [Review guide](#review-guide), [Architecture](#architecture), [Risks](#risks)
- [Verification](#verification), [Rollout and follow-ups](#rollout-and-follow-ups), [Request](#request)

## Small PR

```markdown
## Summary

Pressing Enter twice in the invite form sent two invitations: the button was disabled only after the request returned.
It is now disabled on submit.

- close #311

## Verification

- `npm test -- invite-form`: 9 passed, new case "ignores a second submit"
- Double Enter in the browser: 2 requests before, 1 after

## Request

- Model: `<model>`, tool: `<tool>`
- Asked to stop duplicate invitations.
- Diff not yet reviewed by a human.
```

## Summary

Problem or capability first, then the result, then why this approach. One issue per line as a list item, so GitHub shows its title: `close` closes it on merge, `refs` keeps it open.

```markdown
## Summary

Uploads over 10 MB failed silently because the client dropped the body of a 413 response.
The client now reports the error and retries once with chunked transfer. Raising the server limit was rejected: the proxy enforces its own.

- close #482
- refs #490

In short: large files now upload. If one still fails, the user sees why.
```

- Stacked: `Stacked on #480; only the last two commits belong to this PR.`
- `In short:` only in large PRs, for readers outside the module. If it makes no sense, rework the summary, or the change.

## Changes

Rows are modules or behaviors, not files. Small PR: bullets.

```markdown
## Changes

| Module          | Before                     | After                                       | Why                                      |
| --------------- | -------------------------- | ------------------------------------------- | ---------------------------------------- |
| `upload/client` | Swallowed non-2xx response | Maps 413 to `PayloadTooLarge`, retries once | Callers can tell size from network error |
| `cli/upload`    | Printed "failed"           | Prints the mapped error and a hint          | Users can act on it                      |

**Breaking:** `upload()` rejects instead of resolving `undefined`. Callers must handle the error.

Skip in review: `package-lock.json`, `src/generated/`.
```

The layout itself changed → responsibility tree:

```text
server/
├── routes/      accept and validate input
├── domain/      own the invariants (new, moved out of routes/)
└── adapters/    talk to external systems
```

## Review guide

```markdown
## Review guide

1. `refactor(upload)`: moves code, no behavior change
2. `feat(upload)`: the actual change, start at `UploadClient.send`
3. `test(upload)`: retry cases

Look closely at the retry cap in `send`: a mistake there loops forever.
```

## Architecture

Use a diagram when it explains faster than prose. Nodes are real modules or symbols; labels are calls, events or data.

| Changed                                | Diagram                                                    |
| -------------------------------------- | ---------------------------------------------------------- |
| Module boundary, cross-module feature  | `flowchart LR`                                             |
| Ordering, async, retries, cancellation | `sequenceDiagram`, each `alt` branch matches a code branch |
| Transitions, terminal states           | `stateDiagram-v2`                                          |

New flow:

```mermaid
sequenceDiagram
  participant C as CLI
  participant U as UploadClient
  participant S as Server
  C->>U: upload(file)
  U->>S: PUT /assets
  alt 413 Payload Too Large
    S-->>U: 413
    U->>S: PUT /assets (chunked)
    S-->>U: 201
  else success
    S-->>U: 201
  end
  U-->>C: AssetUrl
```

Fixed flow: `Before` and `After` at the same level, then name the step that differs.

````markdown
**Before**

```mermaid
stateDiagram-v2
  Idle --> Sending: submit
  Sending --> Sending: submit
  Sending --> Done: response
```

**After**

```mermaid
stateDiagram-v2
  Idle --> Sending: submit
  Sending --> Done: response
```

Removed: `Sending --> Sending`. A second submit is now ignored.
````

## Risks

```markdown
## Risks

| Must hold                   | Failure mode                | Protection                     | Evidence                             |
| --------------------------- | --------------------------- | ------------------------------ | ------------------------------------ |
| At most one retry           | Endless loop on lasting 413 | `attempt` counter, cap of 1    | `upload.test.ts` "retries only once" |
| A retry creates no new file | Duplicate asset             | Server dedupes by content hash | Not verified                         |
```

Scan for:

- Input validation, auth, secrets in logs or error payloads
- Failure mapping, retries, duplicates, concurrency, ordering, cleanup
- Schema changes, backfills, rollback
- UI: loading, error, empty, stale, repeated action

An open question stays `Not verified`; don't turn it into a claim.

## Verification

Show the change working; don't only say it does.

| Change            | Proof                                                |
| ----------------- | ---------------------------------------------------- |
| Bug fix           | Same input before and after, with both outputs       |
| Performance       | Same workload on both sides, several runs            |
| CLI, build output | Captured output, never retyped                       |
| New API           | The code a caller writes                             |
| UI                | Before and after captures, under `## Visual changes` |
| Refactor          | Existing tests pass unchanged                        |

- "Before" is the base branch or production, never a faked revert.
- Look at every capture and measurement: does it show the right thing?

Bug fix or CLI:

````markdown
## Verification

- `npm run lint`, `npm run typecheck`: pass
- `npm test`: 214 passed

`upload big.bin` (12 MB):

```text
Before: failed
After:  uploaded big.bin (chunked, 1 retry)
```

Not checked: uploads through the production proxy.
````

Performance:

```markdown
`npm run bench -- parse`, 10 runs each, same machine, 5 MB fixture:

|        | Base       | This PR    |
| ------ | ---------- | ---------- |
| Median | 412 ms     | 268 ms     |
| Range  | 401-430 ms | 261-280 ms |
```

New API:

````markdown
```ts
const url = await upload(file, { onRetry: (reason) => log(reason) })
```
````

## Rollout and follow-ups

```markdown
## Rollout and follow-ups

- Run `npm run migrate` before the deploy. Rollback: `npm run migrate:down`, loses no data.
- Behind `chunked-upload`, off by default.
- Resume after a dropped connection is missing: #495. Does not block merge.
```

## Request

For PRs written with an agent: the intent behind the change. Only what the user stated, paraphrased, in order: request, constraints, corrections. No own reasoning, private remarks, names or secrets. Model or tool unknown → `unknown`.

```markdown
## Request

- Model: `<model>`, tool: `<tool>`
- Asked to retry uploads that fail with 413.
- Constraint: retry at most once.
- Corrected: show the error in the CLI instead of logging it.
- Diff not yet reviewed by a human.
```
