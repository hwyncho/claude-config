---
name: self-review
description: Review the user's own change before it goes to reviewers — hold it to the ticket and spec, test whether the decisions made while implementing hold up, look for defects, run the repository's checks, and report each finding with a recommended fix, changing nothing the user has not approved. Use when the user asks for a self-review of their uncommitted or not-yet-reviewed work, to check the choices made while implementing, or to self-review again after fixes (e.g. "셀프 리뷰 해주세요", "커밋하기 전에 셀프 리뷰를 진행해주세요", "구현하면서 정한 것들이 타당한지 검토해주세요", "다시 셀프 리뷰 해주세요"). Use this rather than the built-in /code-review when the request is a self-review. For someone else's PR, use pr-review instead; for reviewing the spec itself, use prd-review.
argument-hint: "[base commit, branch, or path]"
---

# Self Review

How to review my own change before a commit or before reviewers see it; reviewing someone else's PR belongs to `pr-review`, and reviewing the spec itself to `prd-review`. CLAUDE.md `Code Style` already asks to verify before reporting done and to keep everything that describes the code in step; this skill is the deeper pass the user asks for. The built-in `/code-review` hunts bugs in the diff; this review also holds the change to the ticket and tests its decisions, and does not start `/code-review`. Loading this skill authorizes no fix, commit, push, or post (CLAUDE.md `Commit Workflow` and `Approval`).

## ⚖️ Precedence

- The repository's rules come first for what they cover: AGENTS.md, CONTRIBUTING.md, review checklists, the checks CI runs.
- Read the project memory before starting: what this repository's reviewers usually point out (add those axes to the focus areas), verification commands, limitations accepted earlier, items deliberately left for later. This skill does not repeat them.
- A project exception in its CLAUDE.md or memory wins over this skill for that project.

## 🚦 Stages

| The user says | Do | Stop at |
| --- | --- | --- |
| "셀프 리뷰 해주세요", "커밋하기 전에 셀프 리뷰를 진행해주세요" | Review (below) and write the note | A report: findings, questions for the user with a recommendation each, the note path |
| "권장안대로 고쳐주세요", "1·3번만 고쳐주세요" | Apply exactly the approved items, then After Fixes | A report of what changed and the check results |
| "다시 셀프 리뷰 해주세요" | Review the diff since the last pass and the status of each earlier item | The same report, in a new note |

- The usual place in a task: implement → descriptions in step (CLAUDE.md `Code Style`) → self-review → the approved fixes → descriptions and checks again → commit, push, PR, each only when asked.
- When the user's instruction runs past this step (e.g. "셀프 리뷰 후 커밋하고 PR 올려주세요", "커밋 단계 전까지 진행해주세요"), the recommended fixes count as approved, and so do defects found while fixing. Stop before committing, with the report so far, when a fix would change a decision made while implementing: one of the choices listed in Review 2, or a contract already published or agreed (a spec, a handoff to another team). Correcting an unintended defect is not a decision change, even when it changes an error code. A question for the user — behavior the ticket does not settle, such as a new error or input rule — is not approved by such an instruction: leave it out, apply the rest (and commit only when the instruction includes the commit), and ask in the report. The note is still written, and its summary goes into the final report.
- When the request names only part (only the decisions, no independent reviewer, no checks), do that part and list the skipped steps in the report. A request about the decisions alone means Review 2 and 4, with the independent reviewer on those decisions.

## 🔎 Review

1. **Scope**: the base (the merge-base commit with the branch the change targets, the parent branch in a stack) and the changed files, including untracked files that belong to the change; name any left out. For work already committed, `<base>...HEAD` plus the working tree; outside git, the diff against the installed copy or a backup. A branch or commit given as the argument is the base; a path narrows the scope. A change across repositories gets one note with a base and file list per repository; checks run per repository, the independent reviewer per PR.
2. **Intent**: read the ticket's acceptance criteria, the spec, and the design notes literally, or, without them, the user's request and the PR body draft; say which in the note. Put the change's intent in a sentence or two. If the change bundles unrelated work or is too large to review well, recommending a split comes first. List the decisions made while implementing (behavior, contracts, error codes, defaults, names, what was left out of scope) from the conversation, memory, and notes.
3. **Read the diff as a reviewer**: files with the most logic first, skipping generated ones; whole files where a hunk lacks context; the callers and consumers of what changed. For each rewritten or removed line that looks deliberate (a guard, a special case, an odd value), read why it was there (`git log -L`, `git blame`, the PR that added it) and confirm that reason no longer holds. A document, runbook, or chart counts too: read it as its reader would and check each factual sentence against its source.
4. **Test each decision**: the primary source it rests on (the owning component's code, the repository's precedent, the spec text, the real environment read-only), the alternatives and why not, and what breaks if it is wrong. A decision that rests on a guess becomes a finding.
5. **Deployment**, when the change has any: the prerequisites it needs (environment variables, install values, migrations, upgrade order) against the real environment's settings, read-only. Say whether the change was verified where it runs.
6. **Other work in flight**: my other open PRs and branches, and others' open PRs in the same repository, that touch the same files or contracts; a workable merge order.
7. **Checks**: run what the repository defines (build, format, lint, type check, tests, generated files up to date) on the final state, and record the commands and results. A failure is a finding unless it fails the same way on the base; a green CI does not replace this. For a new test that guards a fix, revert the fix or invert the condition once, confirm the test fails, then restore it and re-run.
8. **Independent reviewer**: a fresh subagent that gets the change, the ticket and spec, the PR body draft's claims, and the decisions as plain statements, but not this review's findings or reasoning (brief: `references/reviewer-brief.md`). It works read-only in the same tree: no edits, formatters, or auto-fixing hooks, and checks only in forms that change no files; do not run this review's checks while it runs. Adopt each of its findings only after re-checking it against the code or a primary source, and put the dropped ones in 버린 후보 with why. When its verdict on a decision still differs from this review's after re-checking, put both, with their evidence, to the user as a question. If it fails, retry once; if it still fails, say in the report that it did not run. Skip it only for a trivial change (a typo, a comment) and say so in the report.

## 🎯 Focus Areas

Every self-review checks these three, in this order.

1. **The change does what it claims.** The acceptance criteria and spec are met as written; where the repository keeps API specs, a new route has one, and responses and errors match it. When a PR body or its draft exists, its plan, scope (including what it puts out of scope), stated impact, and test claims match the code. That existing code omits something (a spec, a check, a test) is no reason for the change to omit it; `선례 있음` covers following a precedent, not repeating an omission. A departure from a spec sentence, even one a reviewer asked for, is a finding until the spec's owner agrees to it.
2. **Everything that describes it agrees.** CLAUDE.md `Code Style`'s rule on keeping everything that describes the code in step, including comments and TODOs the change makes stale or completes, the old key phrases of a reversed decision, and example config defaults (`.env.example`, chart values). Where the repository's earlier commits of the same kind updated a file (a new API also updating AGENTS.md or the spec), this one does too.
3. **Security.** Who can now do what: a new permission scoped as narrowly as the precedent (named resources, explicit mappings), and who gains or loses an action because of it. Input from a trust boundary (requests, uploads, other services' responses) traced to where it is used (queries, commands, file paths, logs, outbound calls), and handled like the repository's existing validation and authorization; a check the change bypasses or loosens is a finding. Secrets and keys kept out of code, logs, messages, and plain config; credentials that do not outlive the request or leak into background work; images and containers that do not widen privileges; new dependencies and images checked against the repository's vulnerability scan.

Beyond these, the defects past self-reviews and reviews caught:

- **Meaning**: null vs missing vs zero; missing data never filled with a default; denominators and units defined.
- **End to end**: an identifier or invariant enforced at the boundary still holds in the returned keys and at every consumer.
- **Time**: inner timeouts tied to the outer deadline; lock before reading what will be written; races across replicas and during a rollout; work after an irreversible step finishes even if the requester leaves; startup work bounded in time.
- **Input**: only real combinations pass; empty segments and repeated keys handled; format rules match the owning component's real ID rules.
- **Failure paths**: a broken response is not read as an empty success; no ignored exit code, `|| true`, or catch that turns an error into a default; error classes follow the repository's rules; a failed later step leaves nothing behind (volumes, rows, secrets).
- **Upgrade and rollback**: resources the old version leaves behind; values or image tags that override each other; versions and pins that disagree across files or release branches.
- **Types**: models that forbid impossible field combinations.
- **Tests**: they lock the boundaries and branches, set up the state they assert, and fail without the fix.
- **Reuse**: existing helpers and precedents, dead code, shadowed variables.

## ✅ Before Writing a Finding

- Confirm it in the code: the trigger (input, state, configuration) and the affected path, naming the caller or test after checking it. Claim no more impact than the evidence shows. If it cannot be confirmed, mark it unverified or drop it.
- Style that a formatter or linter settles is not a finding; a failing lint run is one finding, not a list of nits. Write a repeated problem once and list the other locations.
- Give it one severity (`bug`, `should-fix`, `nit`, `테스트 공백`) and, when it applies, one origin: `기존과 같음` (the base behaves the same; out of scope unless the user says otherwise, since changing it may break an "unchanged behavior" criterion) or `선례 있음` (the change follows a repository precedent). Write them as is in the note.
- Give each a recommendation: fix now (and how), or leave it (a known behavior to state in the PR body, a follow-up) and why.

## 📝 Note and Report

- Note `<workspace>/.claude-drafts/<ID>-self-review.md` (CLAUDE.md `Draft Files`), where `<ID>` is the ticket key (with the part when one ticket has several PRs, e.g. `PROJ-12-pr2`) or, without a ticket, the branch name with `/` replaced by `-`; a later pass gets its own file (`…-self-review-r2.md`).
- Write the note's sections and the report in chat as in `references/note-format.md`.
- Where results go: design decisions and accepted limitations into the PR body draft (CLAUDE.md `Code Style`); the review's history, and items deliberately left with their reasons once the user has decided, into project memory. Never into the ticket or a commit message.

## 🔁 After Fixes

- Apply only the approved items (in a run-past instruction, Stages decides). Add or adjust a test wherever behavior changed and confirm it fails without the fix, then restore it; where the repository has no test setup, record the verification used instead (a render, a diff, a run).
- Redo the descriptions check (CLAUDE.md `Code Style`, `git grep` for the old statements) and the full checks on the final state.
- Add 반영 결과 to the note: what changed, the tests, the docs, the commands and results. Report a new problem found while fixing instead of fixing it unasked (in a run-past instruction, Stages decides).
