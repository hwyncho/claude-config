---
name: git-workflow
description: Default formats and procedures for issue references (GitHub issues, Jira tickets, and other trackers), branch names, commit messages, the documentation-consistency pass, PR titles and bodies, and replies to PR reviews. Use before creating a branch, writing a commit message, opening or editing a PR, rebasing or pushing more commits to an open PR, or replying to review comments, and as soon as a review arrives on the user's own PR (e.g. "커밋해줘", "PR 만들어줘", "브랜치 만들어줘", "리뷰가 게시되었습니다. 확인해주세요", "리뷰에 답해줘"), including in repositories that have their own commit or create-pr skill, to cover what that skill leaves out. For reviewing someone else's PR, use pr-review instead; for writing or updating the issue or ticket itself, use issue-ticket.
---

# Git Workflow

Defaults for branch, commit, PR, and review-reply work; reviewing someone else's PR belongs to `pr-review`, and writing or updating the issue or ticket itself to `issue-ticket`. Committing, pushing, opening a PR, and posting replies still each need an explicit request (CLAUDE.md `Commit Workflow` and `Approval`); loading this skill authorizes none of them.

## ⚖️ Precedence

- Repository rules come first for what they cover: CONTRIBUTING.md, AGENTS.md, a project CLAUDE.md, the repository's own skills (e.g. `commit`, `create-pr`), and its PR and issue templates.
- A convention seen only in the history (e.g. past commits in `feat: …` form) is not a repository rule: unless one of those written sources states it, use this skill's format without asking.
- When they define the format of an artifact — a commit message, a PR title or body, a review reply — take that artifact's whole format from them, language and wrapping included, instead of mixing in parts of this skill's format. Use this skill for the steps they do not address (e.g. the documentation-consistency pass, the review round, issue references).
- An exception I decided for a specific project (recorded in its CLAUDE.md or memory) wins over both, for that project only.
- No trailers in commit messages and no generation footers in PR bodies, issues, or comments — CLAUDE.md `Commit Workflow` holds that rule.

## 🔗 Issue References

Projects track work in different tools (GitHub Issues, Jira, and others). Find out which one this project uses, then reference the work item the way that tool links it.

- Which tracker: follow the repository's rules (its own `commit`/`create-pr` skills, CONTRIBUTING.md, a project CLAUDE.md) or a project exception in memory. Otherwise infer it from the task (a Jira key, a GitHub issue URL), the current branch name, and recent commit subjects on the default branch. If it is still unclear, ask.
- Take the ID from the task or the branch name. Leave the prefix out only when the user says there is no issue, or for work that conventionally has none, such as a version bump or a release. Otherwise, if neither the task nor the branch name has an ID, ask once instead of guessing.
- `<ISSUE_KEY>` below is the form the tracker uses in titles:

| Tracker | In branch names | `<ISSUE_KEY>` in commit and PR titles | PR body `## Issue` |
| --- | --- | --- | --- |
| GitHub Issues | `gh-<ISSUE_NUMBER>` (lowercase like the rest of the branch name) | `GH-<ISSUE_NUMBER>` | `Closes #<ISSUE_NUMBER>` (closes the issue on merge) |
| Jira | the key as is, uppercase (`PROJ-123`) | `PROJ-123` | `- [PROJ-123](<ticket URL>) <ticket title>` |

- **GitHub:** do NOT use `#<ISSUE_NUMBER>` in titles: git strips lines starting with `#` as comments whenever the message goes through an editor (`--amend`, rebase reword). GitHub autolinks `GH-<ISSUE_NUMBER>` to the issue as well. `#` belongs only in the PR body's `## Issue`.
- **GitHub:** when one issue spans several PRs, only the last PR's `## Issue` says `Closes #<ISSUE_NUMBER>`; earlier PRs write `- #<ISSUE_NUMBER> — <the part this PR covers>`, so the first merge does not close the issue.
- **Jira:** a branch, commit, or PR is linked to the ticket when its name, message, or title contains the key, and Jira's docs ask for the key in capital letters — keep it uppercase even inside an otherwise lowercase branch name. A PR is linked through its title or its source branch name, not its description.
- **Jira:** in the PR body, link the ticket with the key visible as the link text; never paste a bare URL. Take the URL and title from the task, the ticket, or earlier PRs in the project, never from a guessed domain; without the URL, write `- PROJ-123 — <ticket title>`.
- **Jira:** do NOT write smart-commit commands (`#comment`, `#time`, `#<transition>`) after a key in a commit message unless asked. Where smart commits are enabled, pushing such a commit comments on, logs time to, or transitions the ticket.
- **Other trackers** (e.g. Linear `ENG-123`): use the key form that tracker links, in the same three places, and never start a title with `#`.

## 🌿 Branch Names

- Name branches `<TYPE>/<ISSUE_REF>-<description>`; when there is no issue, use `<TYPE>/<description>`.
  - `<TYPE>`: the same types as commit messages (`feat`, `enhance`, `refactor`, `docs`, `fix`, `style`, `chore`).
  - `<ISSUE_REF>`: the tracker's branch form from Issue References (`gh-12`, `PROJ-123`); commit and PR titles read their `<ISSUE_KEY>` prefix from it.
  - `<description>`: a few lowercase English words joined by `-`.
- Examples: `feat/gh-12-order-wizard`, `feat/PROJ-123-order-wizard`, `docs/fix-readme-typo`

## ✍️ Commit Messages

- Commit messages should be written appropriately based on the changes in the staged files.
  - Files that are not staged or untracked will not be checked.
- Stage by path only the files this change touched — never `git add -A` or `git add .`. Before committing, check `git status` and leave out unrelated changes (e.g. a formatter rewriting untouched files); write the message from `git diff --staged` alone.
- Please write commit messages in the following format:

  ```
  <ISSUE_KEY> [<TYPE>] <Summary>

  - <Detail 1>
  - <Detail 2>
  ```

- Prefix the related issue as `<ISSUE_KEY>` (see Issue References); when there is no issue, omit the prefix and write `[<TYPE>] <Summary>`.

### 🎯 `TYPE` Guide

- `feat` : Add new features
- `enhance` : Improve or enhance existing features
- `refactor` : Code refactoring (improving code structure without changing functionality)
- `docs` : Documentation changes (README, comments, etc.)
- `fix` : Bug fixes
- `style` : Code formatting, missing semicolons, etc. (does not affect functionality)
- `chore` : Build process, package manager settings, etc.

### 📐 Writing Rules

- The `Summary` must be no longer than 50 characters, not counting the `<ISSUE_KEY> [<TYPE>]` part.
- Add a blank line between the `Summary` and the `Details`.
- The `Details` must be broken every 72 characters, counted as display width (a Korean character takes two columns).
- The `Summary` must be in English, and the `Details` must be in Korean.
- The `Summary` must be written as a command (e.g., Add, Fix, Update).
- There must be no periods at the end of the `Summary`.
- Describe the change itself, never the review process — do NOT write "apply review feedback", "address review #N", "리뷰 반영" and the like. The review context lives in the PR thread, not in the commit message.

### 🔖 Examples

```
GH-123 [feat] Add user authentication system

- GitHub OAuth 2.0 PKCE 플로우 구현
- JWT 토큰 기반 인증 미들웨어 추가
- 사용자 세션 관리 기능
```

With Jira, the same title reads `PROJ-123 [feat] Add user authentication system`.

### 🚫 Don’ts

- Using periods in the title
- Ambiguous messages ("fix bug", "update code")
- Including multiple features in a single commit
- Mentioning the review process ("apply review feedback", "리뷰 반영") instead of the change itself

## 🧹 Documentation-Consistency Pass

- **Documentation-consistency pass** — before every commit, and again whenever commits are added to or rebased onto an open PR, check the final implementation against CLAUDE.md `Code Style`'s rule on keeping everything that describes the code in step with it (its scope and method), and fix what drifted in the same PR:
  - Especially when the approach was reversed mid-work, leftover statements from before the turnaround can assert the exact opposite.
  - If the pass changes files the user has not seen yet (e.g. at commit time, after the diff was shown), show those changes and stop before committing. When the go-ahead came before the work and ran through the commit (e.g. "셀프 리뷰 후 커밋하고 PR 올려주세요", or "커밋, 푸시 후 회신" for a review round), commit instead and list those changes in the report; a "커밋해줘" given after seeing the diff covers only that diff. The PR itself still goes through Pull Requests: show the title and body before `gh pr create`.
  - The PR body is an outbound post: propose changes as a draft and edit it only after approval. While the PR is under review, do not edit the body on each push; note what has drifted and update it once after the reviewer approves (`references/review-replies.md`). If the repository's own rules set a different timing, follow them for timing; CLAUDE.md `Code Style`'s scope and method still apply.

## 🔁 Review-Response Commits

- **Review-response commits are one commit per review comment** — never batch multiple review comments into one commit or group them by file. If several comments touch the same file, apply and commit them sequentially (verify each).

## 🔀 Pull Requests

- The title and body are an outbound post: write them to a draft file, show it, and run `gh pr create` or `gh pr edit` only after approval (CLAUDE.md `Outbound Drafts and Posting`).
- If the project pairs PR events with ticket transitions (its CLAUDE.md or memory says so), load `issue-ticket` (PR Events and Close) right after posting or merging the PR, and end the report with the transition and its comment draft for approval.

### 🏷️ Title

- Please write the title of pull request in English.
- Please write the title of pull request in the following format:

  ```
  <ISSUE_KEY> [<TYPE>] <Summary>
  ```

- Use the same prefix rule as commit messages, since the PR title becomes the merge commit subject: `<ISSUE_KEY>`, or no prefix when there is no issue. Jira also links the PR through this title.
- **Backport PRs** (e.g. release → dev/main): keep the original PR title unchanged and append a parenthesized marker naming the target branch — do NOT rewrite the Summary as "Backport … from …". In the body, state the original PR number and that it is a cherry-pick.

  ```
  <ISSUE_KEY> [<TYPE>] <Summary> (backport to <TARGET_BRANCH>)
  ```

- `<TYPE>`: the same types as commit messages (see `TYPE` Guide above).

#### 🔖 Examples

```
GH-123 [feat] Add user authentication system
GH-123 [feat] Add user authentication system (backport to dev)
PROJ-123 [feat] Add user authentication system
```

### 📝 Description

- Please write the description of pull request in Korean.
- Fill the `## Issue` section the way Issue References gives for the tracker: GitHub `Closes #<ISSUE_NUMBER>`, Jira a link whose text is the key.
- Do NOT hard wrap sentences in the PR body. Keep each sentence on a single line and let the Markdown renderer wrap it; only preserve the structure of code blocks, tables, and lists.
- Keep the PR body in sync with the branch (see the documentation-consistency pass): after adding commits or rebasing, check that Changes, Test Plan (test counts, verification results), and Anything else (commit count, stack, merge order) still describe the final state. During review, the update waits for the reviewer's approval (see the pass).
- Before editing a PR body, fetch the current one (`gh pr view <PR_NUMBER> --repo <owner>/<repo> --json body --jq .body`) and edit on top of it, so changes made by others or by bots (e.g. an appended Jira link) are not overwritten by a stale local draft.
- If the repository has its own PR template (e.g. `.github/PULL_REQUEST_TEMPLATE.md`), use it. Otherwise read `references/pr-template.md` and write the body in that format.

## 💬 Review Replies

- When a review arrives on my PR, and before replying to a review comment or to a review itself, read `references/review-replies.md`: the review-round procedure, the reply layout (summary first, then labeled parts), opening lines, terms, posting, and examples.
