---
name: create-interview
description: Interviews the user about an idea or plan until every open decision is settled, then captures or implements it.
disable-model-invocation: true
license: MIT. Adapted from mattpocock/skills. See LICENSE.txt
---

# Interview a plan

Ask **every** question (follow-ups, confirmation, destination) through the harness's structured question tool.

- Prompt dismissed: pause with a short status naming the open decision. Never move the question into chat.
- No such tool: ask in chat in the same format, numbered, then end the turn and wait.
- Asynchronous tool: keep the question pending until the user replies.

## 1. Find the facts yourself

Never ask the user for a fact you could look up (files, code, tools, docs, web): look it up or dispatch a scout. Evidence inconclusive: ask the user to choose a fallback. Decisions are the user's: put each to them and wait.

1. Skim the file tree and root docs yourself.
2. Scouts: one per independent area the idea touches (e.g. billing, email, admin UI), max 4, in parallel. An outside question (library docs, prior art, limits, pricing) is an area for a web scout. No code yet, or a few files: none, read them yourself.
3. Dispatch scouts read-only, with a fresh context, in the background, on the cheapest fast model the harness offers (e.g. `haiku`, `gpt-6-luna`), set explicitly. No subagents: look it up yourself. Brief each with one area and the decisions its findings feed:

   ```text
   Idea: group overdue-invoice reminders per customer.
   Area: email sending. Find: what triggers reminders, how recipients are grouped, existing tests.
   Feeds: one email per customer or per invoice; reuse the current job or add one.
   Return max 10 bullets: `path:line` or URL: fact. List what you could not find. No code dumps, no recommendations.
   ```

4. Never block on a running scout: only the questions downstream of it wait. Ask the rest now.
5. Scouts locate; you judge. Open the cited lines or pages before a finding shapes a recommendation or enters the spec.

## 2. Interview in rounds

Interview relentlessly until every material branch is settled or explicitly delegated and nothing is left for you to assume. Never stop at a round count or at "good enough". Skip questions whose answer changes nothing. An assumption is a question: ask it; never state it or write it into the recap or spec.

1. Start from what the user already settled. Map each open decision to its prerequisites. Ready: no other answer this round and no running scout can change it.
2. Ask **all ready decisions** in one numbered round, one question each. Tool limits batch size: ask those that unlock the most work first, the rest after the reply.
3. Each round, also raise what the user did not think of that would improve the idea: a missing case, a failure mode, a simpler or stronger alternative, an adjacent need, existing code or prior art a scout found. Ask each as a decision with your recommendation; never fold one into the plan unasked.
4. Record answers, drop dead branches, recompute what is ready. Challenge ambiguous rules with a concrete counterexample: "Paying today stops reminders. If a customer pays one of two invoices, does the other reminder still go out?"
5. Scout again when an answer opens an unknown affecting a pending decision.
6. Repeat from 2 until nothing is open and no improvement is left to raise.
7. Recap behavior, boundaries, and success criteria; confirm through the tool, with section 3's question in the same round. A correction reopens the affected branches; confirm the revised recap before acting.

### Phrase the questions

- Short title, one short question in everyday language, the user's words for the people and things involved.
- Choice: phrase it so "yes" accepts your recommendation. That option first, marked `(Recommended)`. Allow a custom answer.
- **Every option**: short label plus one sentence on what the user will see or the system will do, with a small example when it shows the difference. Put the outcome in the tool's option description, or beside the label if the tool takes only strings.
- Finding drives an option: cite it.
- Fact only the user knows: ask for the exact value as free text.

**Should a customer get one email for all overdue invoices?**

- **Group invoices (Recommended)** — A customer with three overdue invoices gets one email listing all three.
- **Send separately** — The same customer gets three emails, one per invoice.

**Should reminders pause while an invoice is disputed?**

- **Pause (Recommended)** — A disputed invoice gets no reminder until the dispute closes. Reuses the status in `disputes.ts:18`.
- **Keep sending** — A disputed invoice gets reminders like any other.

## 3. Choose what happens next

Honor an explicit choice. Otherwise ask **What should happen next?** alongside the recap, your recommendation first:

- **GitHub issue** — Publish the agreed specification as a new GitHub issue.
- **Repository specification file** — Save the agreed specification in the repository (default `docs/agents/SPEC.md`).
- **Implement now** — Make and verify the agreed changes in this session without creating an issue or specification file.

**Implement now**: skip step 4, proceed with the confirmed plan without a second confirmation, report the result and verification.

## 4. Write the developer handoff

1. Repository file: check whether the path exists before proposing an update; preserve unrelated material. GitHub issue: resolve an ambiguous target repository through the question tool.
2. Draft the specification with a descriptive title, for the developer who opens it without the interview, detail proportional to the change:
   - **Problem and scope** — actor or system, current behavior, desired outcome, explicit exclusions.
   - **User stories and acceptance criteria** — per distinct user goal: who needs what and why, then observable pass/fail examples for the normal path and the boundaries that change behavior. Internal work: the consumer and its required contract. Example: "Billing admins need overdue balances for month-end reconciliation. Given no overdue invoices, downloading the CSV returns the agreed header and zero data rows."
   - **Behavior and contracts** — agreed trigger, inputs, outputs, and state changes, precise enough to implement. Permissions, ordering, retries, and error behavior where they affect the outcome.
   - **Implementation context** — verified scout findings as `path:line`: entry points, relevant files or interfaces, constraints, reusable code. Consequential decisions with rationale. Choices left to the implementer. Agreed sequencing, migration, or rollout dependencies.
3. Read the draft as a new contributor: can they locate the starting point, implement each rule, and tell whether it works? Replace references to the conversation with the actual decision. A gap that would change behavior or acceptance: reopen it through the tool and confirm the revision. Verify cited paths; distinguish agreed rules from implementation suggestions.
4. File: create the parent directory if needed, save, read back, return the path. Issue: follow [references/github-issue.md](references/github-issue.md) and return the verified issue URL. Reference unreadable: stop and say so; never publish from memory.
