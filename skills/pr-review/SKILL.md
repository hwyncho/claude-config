---
name: pr-review
description: Review someone else's pull request as a reviewer — examine it, propose a verdict (approve, comment, or request changes), draft the review body, and post it only when the user says to. Use when the user asks to check or review another person's PR, asks whether it can be approved, asks to re-check it after the author's changes, or asks to post the review (e.g. "PR 의 내용을 확인해주세요", "approve 할 수 있을지 확인해주세요", "다시 확인해주세요", "리뷰 게시해주세요"). For replies to reviews on the user's own PR, use git-workflow; to review the user's own change, use self-review.
argument-hint: "[PR URL or owner/repo and number]"
---

# PR Review

How to review another person's PR; replies to reviews on my own PRs belong to `git-workflow`, and reviewing my own change to `self-review`. CLAUDE.md `Outbound Drafts and Posting` covers every post (draft files, verification, approval, the final re-read); this skill adds what is specific to reviews. Loading it authorizes no post.

## ⚖️ Precedence

- The repository's review rules come first for what they cover: CONTRIBUTING.md, AGENTS.md, a review checklist in the PR template, required checks.
- Read the project memory's review notes before starting (a reviewer's usual focus, verification commands, mention formats, people whose PRs I review only when asked); this skill does not repeat them.
- A project exception in its CLAUDE.md or memory wins over this skill for that project.

## 🚦 Stages

| The user says | Do | Stop at |
| --- | --- | --- |
| "PR 의 내용을 확인해주세요", "approve 할 수 있을지 확인해주세요" | Examine, propose a verdict, write the draft file | A report of the verdict, the items, and the draft path |
| "다시 확인해주세요" after the author's changes | Re-review (below) and write the next round's draft | The same report |
| "게시해주세요", "Approve 로 게시해주세요" | Re-read the target and post the draft | The review URL |

- The review event (approve, comment, request changes) is the user's call. Propose one in the draft's title and post the one the user names.
- A bare "게시해주세요" accepts the event the draft proposes. With no draft for the current head, do the first stage and show the draft first.
- Each round is its own post; approval for one round does not carry to the next (CLAUDE.md `Approval`).

## 🔎 Examine

1. **Context**: the PR body, the linked issue and spec, design records, the commit list, and every existing review and comment. Do not repeat a point another reviewer already made. Before reading lines, put the change's intent in a sentence or two. If the change should not exist in this form, or bundles unrelated work or is too large to review well, that is the first item (a different approach, or a split).
2. **Diff**: save it to a file (`gh pr diff <N> --repo <owner>/<repo> > <file>`) and read the files with the most logic first; skip generated files (lockfiles, generated manifests and code, snapshots). Open the whole file where a hunk lacks context. Before calling a deliberate-looking line wrong, read its history (`git log -L`, `git blame`, the PR that added it).
3. **Workspace**: put the PR head in a temporary worktree (`git fetch origin refs/pull/<N>/head`, then `git worktree add`, or a `git archive` copy) for focus area 4 and for reading code around the diff. Before running code from someone outside the team, read what the build and tests will execute — scripts, hooks, CI config, new dependencies — and use a container if anything looks off. Remove the worktree afterwards.
4. **Deployment**: check the prerequisites — environment variables, install values, migrations, upgrade order — against the real environment's settings, read-only. If the change was not verified where it runs (a cluster, staging), reflect that in the verdict.
5. **My side**: whether the PR touches the files or functions of an open PR of mine, changes behavior or contracts I built or call (API responses, resource fields, policy decisions, client call sites), or needs my component to change in step.
6. **Other open PRs** in the same repository: conflicts and a workable merge order.

## 🎯 Focus Areas

Every review checks these four, in this order.

1. **The PR body matches the code.** Treat the body's plan, design, scope (including what it puts out of scope), stated impact ("existing keys are unaffected"), and test claims (commands, counts) as claims to verify against the diff, and read the linked issue's acceptance criteria literally. Behavior the body claims but the code lacks, code that does what the body never mentions, an unmet criterion, and test numbers that differ are all items. A rationale in the body explains a choice; it does not lower the severity of an item the choice causes. Code that departs from a spec sentence without the spec owner's recorded agreement is an item; do not ask for such a departure in a review either.
2. **Everything that describes the change agrees.** Hold the diff to CLAUDE.md `Code Style`'s rule on keeping everything that describes the code in step with it — its scope and its `git grep` method — including comments and TODOs the change makes stale or completes. Where the repository's earlier commits of the same kind updated a file (a new package or API also updating AGENTS.md or the spec), expect this one to as well.
3. **Security.** Who can now do what: a new permission scoped as narrowly as the precedent (named resources, explicit mappings), and who gains or loses an action because of it. Trace input from a trust boundary (requests, uploads, other services' responses) to where it is used (queries, commands, file paths, logs, outbound calls), and compare its handling with the repository's existing validation and authorization; a check the diff bypasses or loosens is an item. Secrets and keys kept out of code, logs, messages, and plain config; credentials that do not outlive the request or leak into background work; containers and images that do not widen privileges; new dependencies and images checked against the repository's vulnerability scan.
4. **It builds and passes here.** In the worktree, run the build, the static checks (lint, format, type check), and the unit tests the repository defines (AGENTS.md, CONTRIBUTING.md, CI config), plus whatever the author lists, and compare the results with the body's claims. A green CI does not replace this. A failing check, here or in CI, is an item unless it fails the same way on the base branch (pre-existing) or is a known flake (rerun it once here and say which; re-trigger CI only when asked). Use a container when a tool is missing.

Beyond these, the defects past reviews caught:

- Failure paths: a failure the code or pipeline hides — ignored exit codes, `|| true`, a catch or fallback that turns an error into a default, a broken response read as an empty success.
- Upgrade and rollback: resources the old version leaves behind, values or image tags that override each other, versions and pins that disagree across files or release branches.
- Edges: null vs missing vs zero, contexts that outlive the request, work racing across replicas.
- Tests: whether they lock the branch they claim (a fix's test fails without the fix) and set up the state they assert.
- Duplication: logic reimplemented where the repository already has a helper or model.

## ✅ Before Writing an Item

A candidate becomes an item only if it passes all three; otherwise drop it or turn it into a question.

- **This PR introduced it or made it worse.** A pre-existing problem is not an item of this PR; if it is worth tracking, mention it in one line as a follow-up.
- **It is confirmed in the code.** Name the trigger (input, state, configuration) and the affected path; "this may break X" names X, the caller or test, after checking it. When I cannot confirm it, ask a concrete question instead of asserting, never a bare "확인 부탁드립니다".
- **Nothing else decides it.** Style that a formatter or linter settles is not an item (a failing lint run is one item, not a list of nits); neither is a choice between equally valid designs (the author's choice stands) or a change the body shows is intentional and that causes no defect.

Record the dropped candidates and why in `## 확인한 것`, so a later round does not raise them again.

## ⚖️ Verdict

- **Approve**: no defect (wrong behavior, regression, widened access), the author's verification reproduces, and the deployment prerequisites hold. Room for improvement alone still approves, with suggestions that are not required.
- **Comment without a defect**: when the review asks a question whose answer I want to see before the PR merges. An approve lets the author merge before answering, and the suggestion that depends on the answer never gets made. The first line still says nothing is required.
- **A defect, or a decision the PR needs first**: propose Comment with the item marked as required, and offer Request changes; so far the user has chosen Comment here.
- **A partial review**: when part of the PR is beyond what I could check (an area that needs a specialist, a step I could not run), name that part in the report; the user decides whether the body says so.

## ✍️ Review Body

- **First line**, for every event: the head commit reviewed and the overall conclusion. Write the short SHA bare, not in backticks, so GitHub links it to the commit.
  - First review: "a1b2c3d 기준으로 확인했으며, 필수 수정 사항은 없습니다." Add "아래는 제안과 확인 질문입니다." when items follow.
  - Later round: "a1b2c3d 기준으로 다시 확인했으며, …"
  - With a required item, make it the conclusion: "a1b2c3d 기준으로 확인했으며, … 은 이 PR 에서 고쳐야 할 것 같습니다."
  - Never post an empty body, even for an approve with nothing new; the first line alone is the body. GitHub cannot edit an empty-body review.
- **Whether an item is required**: never name the merge; use "필수는 아니지만 …", "후속으로 다뤄도 됩니다", "필수는 아니지만 바로 고쳐야 합니다", and for a required change "이 PR 에서 고쳐 주세요".
- **Layout**: a single item gets no number — its required status joins the first line, and short bullets follow. Two or more items get a numbered heading each with the required status in it (`#### 1. … (이 PR 에서 고쳐 주세요)`, `#### 2. … (후속으로 다뤄도 됩니다)`, the same size as the text), required items first and the rest by impact, then short bullets, one fact each, with the alternative apart from the evidence.
- **Each item**: what happens → the code evidence (file, line, function) → an alternative, preferably a precedent in the repository; for a defect, the reproduction conditions and the expected and actual outcome. Claim no more impact than the evidence shows. Write a repeated problem once and list the other locations. Link an item that belongs in another repository as `owner/repo#N`.
- **My side**, when affected: what overlaps, which PR goes first and who rebases, whether I need a follow-up; uncertain points as questions, and only the conclusion in a line when the author and I already agreed on it. When unaffected, say nothing about it.
- **Tone**: ask the author for their change ("…해 주세요", "…해 주시면 좋겠습니다"). State my own follow-up only as conditional ("필요하면 별도 티켓으로 하겠습니다") unless it is already agreed. Do not set schedules for others.
- **Questions**: neutral about intent ("의도적으로 반영하지 않으신 것인지, 아니면 누락된 것인지"), options as "X하는 경우: <결과>", technical background in its own paragraph after the bullets, and close with what is needed ("따라서 … 필요합니다"). When I had to work out what a piece of code does, suggest the comment or name that would have told me, rather than only asking.
- **Leave out**: my verification results, agreement with or summaries of the author's own reasoning, and "no impact on my side" — they go in `## 확인한 것` and memory, the starting point for the next round — as well as greetings, thanks, and praise.
- Examples: `references/examples.md`.

## 📝 Draft and Posting

- Draft file `<workspace>/.claude-drafts/<repo>-pr<N>-review.md` (CLAUDE.md `Draft Files`): the proposed event in the title; `## 리뷰 본문`, posted verbatim; `## 확인한 것`, never posted — commands and results, impact analysis, what I checked and found fine, dropped candidates. A later round gets its own file (`…-review-r2.md`).
- One review per PR per round: bundle every item into the review body. Use inline comments only for a defect on a specific line; such an item keeps its number in the body, with one line pointing to the comment.
- Right before posting, check beyond CLAUDE.md `Right Before Posting` that the PR is still open. If the head moved since the draft, stop: review the new commits, revise the draft (its first line included), and show it again before posting.
- Post the body part from a file, with `gh pr review`, or with `gh api` when it carries inline comments: `references/posting.md`.
- A wrong fact follows CLAUDE.md `After Posting`; edit the review body with the command in `references/posting.md`.
- After posting, report the review URL and record in memory: the event, the URL, each item's status, who holds the ball, and the verification commands that worked.

## 🔁 Re-review

- Diff the new head against the last reviewed commit, and check each earlier item: fixed, answered, or still open.
- Check claims against the head. "반영했습니다" with no new commit, or with an item still open, calls for a question, not an approve.
- Write only what is still open or new. Close an earlier question in a line when the author is waiting on it.
- After a Comment that waited for an answer, read the answer and propose an approve, or draft the suggestion it calls for.
