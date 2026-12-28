# UI Evidence

One before/after pair per affected state, never committed to the repo.

## Capture

1. List every affected surface: page, dialog, component, breakpoint, theme, locale. Shared component or global style → several places that use it.
2. Give each state an id and a title: `settings-connection`, `Settings / Connection`.
3. Check out the base (`$base` from the scope step) beside the branch and install its dependencies:

   ```bash
   git worktree add --detach "$TMPDIR/pr-base" "$base"
   mkdir -p "$TMPDIR/pr/base" "$TMPDIR/pr/head"
   ```

4. Capture both revisions with the same command, using what the repo has: stories, end-to-end tests, or dev server and browser. An existing story or test beats a one-off page.
   - Same viewport, theme, locale, data and ready condition.
   - Demo data only, never real user content.
   - Something moves → short video.
   - Save as `$TMPDIR/pr/base/<id>.png` and `$TMPDIR/pr/head/<id>.png`.
5. Look at every capture. Retake wrong pages and blank, loading, error or half-rendered states, unless that state is the change.
6. UI changed again after a capture → retake After. Base changed the same UI → retake Before too.
7. Can't capture a state → list it with the reason under `## Verification`; don't drop it silently.

## Table

Save the body as `$TMPDIR/pr/body.md`; image paths are relative to it.

```markdown
## Visual changes

| Before                                                          | After                                                          |
| --------------------------------------------------------------- | -------------------------------------------------------------- |
| ![Settings / Connection before](./base/settings-connection.png) | ![Settings / Connection after](./head/settings-connection.png) |
| Settings / Connection, 1440x900, dark                           | Settings / Connection, 1440x900, dark                          |
| Absent                                                          | ![Settings / Connection offline](./head/settings-offline.png)  |
| New state                                                       | Settings / Connection offline, 1440x900, dark                  |

Captured with `npm run e2e -- settings --screenshots`.
```

- Deleted state: `Removed` under After.
- Video: `![](./head/drag.mp4)` alone in its own paragraph, not in a table, or it renders as a link.

## Attach

GitHub CLI uploads the files and replaces the local paths in the body. Needs push access and a version whose `gh pr create --help` lists `--attach`; older → upgrade it.

```bash
gh pr create --title "<title>" --body-file "$TMPDIR/pr/body.md" \
  --attach "$TMPDIR/pr/base/settings-connection.png" \
  --attach "$TMPDIR/pr/head/settings-connection.png"
```

- PR created with another tool → if GitHub CLI is allowed, add the images after: `gh pr edit <number> --body-file ... --attach ...`.
- An attached file the body doesn't reference lands at the end of the body: fix the path.
- Non-zero exit can still have created the PR with some images. Check before retrying, then repair with `gh pr edit`.
- Open the PR and confirm that each image renders and matches its label. Don't test the image URLs with requests; they can return 404 and still render.
- No way to upload → create a draft, replace the table with `Captures for <states> exist but are not attached yet.`, and give the user the file paths and the table with `<drag base/<id>.png here>` in place of each image. Never commit the images instead.
