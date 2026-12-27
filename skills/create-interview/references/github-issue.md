# Publish the specification as a GitHub issue

Use `gh api`: the same REST payload works across CLI versions, with no dependence on a `gh issue create --type` flag. No `gh`: use an authenticated GitHub API client against the target host with the same REST paths, version, and payload. Name the selected repository explicitly in every call.

1. Read the repository's labels and issue types. Match their names and descriptions to the specification, e.g. a billing export fits label `billing` and type `Feature`. Use the repository's actual names, including custom types. Label and issue type are separate fields.
2. Put the title, full Markdown spec, label names, and type name into one JSON payload, built with a JSON serializer so newlines and quotes survive. No suitable label or type: omit the field and report the gap. A failed lookup is not an empty list: check host, permissions, and endpoint, and disclose any unresolved limitation. Never create labels or change organization settings to classify one issue.
3. Create once; keep the issue number and URL. Read it back and check title, body, labels, and type against the payload. GitHub dropped a field: correct the existing issue if permitted. Ambiguous create result: look for the issue before retrying. Report missing metadata alongside the issue URL.

## CLI example

GitHub.com: set `repo` to the selected `OWNER/REPO`. Enterprise host: also pass `--hostname "$host"` and use a REST version supported there. List all pages where applicable.

```sh
gh api --paginate "repos/$repo/labels?per_page=100" --jq '.[] | {name, description}'
gh api -H 'X-GitHub-Api-Version: 2026-03-10' "repos/$repo/issue-types" --jq '.[] | {name, description}'
```

Payload, with the complete specification as `body`:

```json
{"title": "Export overdue invoices for month-end reconciliation", "body": "…", "labels": ["billing"], "type": "Feature"}
```

With the payload in `$payload_file`, create, then verify the returned number:

```sh
gh api --method POST -H 'X-GitHub-Api-Version: 2026-03-10' "repos/$repo/issues" --input "$payload_file"
gh api -H 'X-GitHub-Api-Version: 2026-03-10' "repos/$repo/issues/$number" --jq '{html_url, title, body, labels: [.labels[].name], type: .type.name}'
```

GitHub may silently drop labels or the issue type when the caller lacks access. See [Create an issue](https://docs.github.com/en/rest/issues/issues#create-an-issue) and [List issue types for a repository](https://docs.github.com/en/rest/repos/issue-types#list-issue-types-for-a-repository).
