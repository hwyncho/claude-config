---
name: issue-ticket
description: Draft, split, update, and close work items in the project's tracker — GitHub issues or Jira tickets, including local ticket documents a project keeps — so the body reads as the plan and spec, not a log. Follows the tracker the project uses: the repository's issue templates and gh for GitHub, the project's ticket conventions for Jira. Use when the user asks to write or draft an issue or ticket, split work into tickets, update an issue or ticket to match the branch's commits or a changed spec, tick finished items, or close one (e.g. "이슈 만들어줘", "티켓 초안 써줘", "이 작업을 티켓으로 나눠줘", "커밋 내용에 맞게 이슈 갱신해줘", "PRD 가 바뀌었으니 티켓 본문 고쳐줘", "이슈 닫아줘"). Not for importing a ticket into a local document. For issue keys in branch names, commit messages, and PR titles or bodies, use git-workflow; for reviewing the spec itself, use prd-review.
argument-hint: "[issue number, ticket key, or URL]"
---

# Issue Ticket

How to write and keep up a work item — a GitHub issue or a Jira ticket — so that someone reading it cold knows what, why, and when it is done. Issue keys in branches, commits, and PRs belong to `git-workflow`, reviewing the spec itself to `prd-review`, and importing a ticket into a local document is not part of this skill. CLAUDE.md `Outbound Drafts and Posting` covers every post (draft files, verification, approval, the final re-read); this skill adds what is specific to issues and tickets. Loading it authorizes no post.

## ⚖️ Precedence

- The repository's and the project's rules come first for what they cover: the issue section of CONTRIBUTING.md, issue templates (`.github/ISSUE_TEMPLATE/`), the repository's own issue skill, and the ticket conventions in the project's CLAUDE.md or memory (key prefix, types, required fields, statuses, where local ticket documents live).
- A project exception in its CLAUDE.md or memory wins over this skill for that project.

## 🧭 Tracker

- Which tracker: the repository's rules or the project memory first. Otherwise the key in the task or the branch name — `gh-12`, `GH-12`, `#12`, or a GitHub issue URL means GitHub; another key such as `PROJ-123`, or a Jira URL (`…/browse/PROJ-123`), means Jira — and the prefixes of recent commit subjects on the default branch. If it is still unclear, ask.
- Read the tracker's reference before any stage: `references/github.md` or `references/jira.md`. For another tracker, follow its templates and the rules below.
- Some projects keep tickets as local Markdown documents and copy them into the tracker. Such a document is the ticket body: the same rules apply, it lives where the project says, and it is committed only if the project commits it. Sections it keeps only for local tracking, such as an activity log or an attachment list, stay out of the post.

## 🚦 Stages

| The user says | Do | Stop at |
| --- | --- | --- |
| "이슈 만들어줘", "티켓 초안 써줘", "후속 이슈로 정리해줘" | Draft | The draft path and the open questions |
| "이 작업을 티켓으로 나눠줘" | Split | The ticket-to-PR table, before drafting any ticket |
| "커밋 내용에 맞게 이슈 갱신해줘", "완료 항목 체크해줘" | Update from the Branch | The draft and what changed from the current body |
| "PRD 가 바뀌었으니 티켓 본문 고쳐줘" | Rewrite to a New Spec | The same |
| A PR posted or merged where the project pairs PR events with transitions | PR Events and Close | The transition and its comment draft, in the report on the PR |
| "이슈 닫아줘" | PR Events and Close | The tick changes and the closing comment draft |
| "게시해줘", "올려줘" | Posting | The URL |

- Creating, editing the body, commenting, changing labels, type, status, or any other field, adding links, and closing are each a post that needs its own approval (CLAUDE.md `Approval`).

## ✍️ What a Ticket Holds

- **The plan and the spec, not a log.** What, why, and when it is done. Progress ("did X, then Y"), reverted attempts, verification numbers, self-review results, and notes about syncing copies stay out; they belong in the PR body, the commits, or memory. State lives in the tracker's status field, or in a local document's Status line, not in prose; a field's line holds its value, not a note of who changed it or when.
- **Where decisions go.** Decisions settled while planning go in the ticket (Decisions, Alternatives considered). Decisions made while implementing go in the PR body. Where the project keeps design or policy documents, those are the canonical record, and the ticket names the document instead of copying it.
- **A living spec.** When the spec or the plan changes, rewrite the body to the new version instead of adding a comment. "The ticket's body" means the description, not a comment.
- **The whole plan as checkboxes, up front.** Write every planned item when drafting; later tick them, adding an item only when the plan itself grew. Before closing, make the ticks match what was done.
- **One ticket, one piece of work, one PR** by default. Merge pieces too small to review alone, fold a spike into the first code ticket, and create no epic or parent ticket unless asked.
- **Title**: in the project's working language, phrased as an action so the purpose shows, with the scope in parentheses (e.g. "알림 설정 화면 만들기(이메일·푸시·방해 금지 시간)"). A bug's title names the symptom and where it happens instead of the fix (e.g. "사파리에서 비밀번호를 틀리면 오류 메시지 없이 로그인 화면이 새로고침됨"). Never copy a commit or PR title (`GH-12 [feat] …`). Add a key or category prefix only where the tracker's convention has one.
- **Readers**: planners, designers, and QA read tickets too. Write the top sections (summary, background, requirements, steps and results, acceptance criteria) in plain language about what users see and do; keep code identifiers, file paths, and build details in the developer sections at the bottom, and spell out any term the top sections must use. In a ticket that delivers only an API or another internal piece, the users are its callers: the top sections name the API and say, in plain words, what callers send and get back.
- **Length**: match sibling tickets in the same project, and drop sections that would say nothing.
- **Link, don't inline**: point to code, PRs, specs, and documents rather than pasting them. A file list the template asks for is fine.

## 🧩 Sections

- Use the tracker's template first (see the tracker's reference). Without one, use the default: `references/github-templates.md` for GitHub, `references/jira-template.md` for Jira and other trackers.
- Add these to any template that lacks them, when they have content, named in the template's language: the English name for the default templates, whatever language the body is written in, and the Korean name for a Korean template:
  - Acceptance criteria (완료 조건): testable checkboxes with the values to check ("목록이 20개씩 나온다"), never "works", and each one checkable from what this ticket alone delivers.
  - Out of scope (범위 밖)
  - Decisions (정한 것)
  - Alternatives considered (검토한 대안): each option and why not, as a table or bullets, as sibling tickets do.
  - Open questions (미결 사항): a table of the item, who to ask, and what to assume until the answer comes.
- Place them for the readers: Out of scope right after the requirements or the scope; Acceptance criteria after the requirements, or after Impact in a bug; Decisions and Alternatives considered before the developer sections; Open questions at the end, before References or related issues.
- Where the project's conventions fix the list of sections, add none of these: write an open question's working assumption in the section it affects ("until the answer comes, …") and keep the question in the report.

## 📝 Draft

1. Read the sources: the request, the spec and design documents, related tickets and PRs, and two or three recent tickets in the project for tone and length.
2. Pick the template and write the title and body in the project's working language.
3. Write the draft file `<workspace>/.claude-drafts/<ID>-ticket.md` (CLAUDE.md `Draft Files`), where `<ID>` is the key or, for a ticket that does not exist yet, a short slug. Start the text to post with a header block — the title, the labels or type, the parent, and the links the tracker keeps as fields (for Jira, the template's metadata lines) — and put the body below it. When posting, the header block becomes the title, the fields, and the flags; only the body goes into the body file.
4. A project that keeps local ticket documents uses its own location instead, and the document, less its local-tracking sections, is the text to post: put the evidence in the report or in `.claude-drafts/<ID>-ticket-notes.md`, never in the document.
5. Put open questions in the report and in the Open questions section (see Sections when the project fixes its sections), never as guessed values in the body or the metadata lines. A value carried over from sibling tickets, such as a label, a version, or a component, is a guess unless the user or a source gives it.

## ✂️ Split

- Before drafting any ticket, show a table of ticket, scope, and the PR it becomes, and agree on the count first: fewer PRs take less review time.
- Split along the implementation, not one ticket per user story by rote; when stories share the same machinery, confirm the split with the user.
- Link the tickets to each other (see the tracker's reference).

## 🔄 Update from the Branch

1. Take the ticket from the request, else from the branch name (`feat/gh-12-…` is #12, `feat/PROJ-123-…` is PROJ-123). Without either, ask; if no ticket exists, say so and stop.
2. Read the current title, body, labels or type, and status.
3. Read the branch's commits from the base (`git log <base>..HEAD --format='%H %s'`, where the base is the branch the PR targets) and each commit's files (`git diff-tree --no-commit-id --name-only -r <sha>`).
4. Tick what is done, add planned items the work showed were missing (as plan, not as log), fill a file list the template has, and keep the existing decisions and scope. Report what changed from the current body.

## 🔁 Rewrite to a New Spec

- Rewrite the approach and the acceptance criteria to the new version of the spec, keeping the ticks for work that still holds. Add no "the spec changed" comment unless asked.

## ✅ PR Events and Close

- A transition the project pairs with a posted or merged PR (e.g. to In Review when the PR is posted) is proposed with its comment in the report on that PR; without tracker access, give the user the status to set and the comment to paste (see the tracker's reference).
- Before closing, make the ticks match what was done. On GitHub, the merge of the PR whose body says `Closes #N` closes the issue; on Jira, propose the closing transition after the merge unless the project's automation makes it (see the tracker's reference).
- Closing without a PR — dropped, superseded, or moved — gets a comment with the reason and the follow-up ticket.

## 📮 Posting

- Re-read the target right before posting (CLAUDE.md `Right Before Posting`) and post from the file, the way the tracker's reference gives.
- After posting, report the URL and record in memory what the project tracks about it.
