# create-interview

Get interviewed about an idea or plan until every open decision is settled, then turn the result into a spec or code.

## Usage

Runs only when you invoke it:

```text
/create-interview <your idea>
```

## Examples

```text
/create-interview group overdue-invoice reminders per customer
/create-interview add CSV export to the billing page
```

It looks up facts in the code and docs itself and asks you only for decisions, each with a recommendation:

```text
Should a customer get one email for all overdue invoices?

- Group invoices (Recommended): a customer with three overdue invoices gets one email listing all three.
- Send separately: the same customer gets three emails, one per invoice.
```

At the end you choose what happens next:

- **GitHub issue**: publish the spec as a new issue
- **Repository specification file**: save it, by default as `docs/agents/SPEC.md`
- **Implement now**: build it in the same session

## More

- Full instructions: [SKILL.md](SKILL.md)
- Adapted from [mattpocock/skills](https://github.com/mattpocock/skills), MIT: [LICENSE.txt](LICENSE.txt)
