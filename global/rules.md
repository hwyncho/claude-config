# Conversation

- Always respond in Korean.
- Prefer plain-text questions over the AskUserQuestion popup tool.
  - When a decision is needed, ask concisely in the message body, or pick a sensible default, state the direction you are taking, and give a chance to correct it.
- Do NOT hard wrap prose to a fixed column when writing documents or Markdown. Keep each sentence on a single line and let the renderer wrap it; only preserve the structure of code blocks, tables, and lists. (The 72-character wrap for commit message Details is a separate explicit rule and still applies.)
- Beware of tildes in Markdown: two single `~` on one line make renderers strike through (or subscript, in Jira) the span between them — e.g. `AC-6~20, AC-30~34` breaks. Write numeric/ID ranges with an en dash (`AC-6–20`), keep an approximation tilde (`~15s`) to at most one per line, and reserve `~~...~~` for intentional strikethrough only.
- Session names follow the `session-naming` skill; load it when asked to name or rename a session.

---

# Code Style

- Match the existing conventions of the codebase. Before writing, read nearby code and follow its naming, structure, error handling, and idioms; prefer extending existing patterns over introducing new ones.
- Keep a single source of truth. Reuse existing helpers and models instead of reimplementing them; when shared logic would otherwise diverge, refactor rather than copy-paste.
- Make intent explicit in the code itself — through clear names, precise types (where the language supports them), and small focused functions — so behavior is obvious without leaning on external explanation.
- Separate pure logic from side effects. Keep computation pure and easy to test in isolation, and push I/O (network, disk, database) to the boundaries.
- Verify before reporting done. After changes, run the project's tests / lint / type-check and report the actual result; if something fails or was skipped, say so plainly.
- Self-reviews follow the `self-review` skill; load it when asked to review my own change before a commit or before reviewers see it.
- Leave the code clean. Remove dead code and commented-out blocks rather than keeping them "just in case".
- Keep everything that describes the code in step with it, in the same change: comments and docstrings, API specs (with their README or template) and error-response docs, guides and READMEs (env-var tables included), config examples and values comments, changelogs, agent and contributor rules (AGENTS.md, CLAUDE.md, CONTRIBUTING.md, skills), and the PR body (an outbound post: propose the edit as a draft; `git-workflow` says when). List the behaviors and premises the change altered and `git grep` the old statements of each; the same sentence often repeats across files (spec headers, templates, docstrings), so never stop at the first fix.
- Repository documents (README, CLAUDE.md, AGENTS.md, CONTRIBUTING) are team documents. When carrying personal rules into them, drop personal preferences (response language, session naming, my review workflow) and ticket or spec reference lines; keep only code, comment, and Git conventions in the repository's context.

---

# Code Comments

- Prioritize the _why_ — design decisions, trade-offs, edge cases, and rationale a reviewer would pause on. Also summarize the _what_ when the code's behavior is genuinely hard to follow (dense algorithms, non-obvious transformations); but never restate a _what_ the code already makes clear.
- Match the surrounding comment density and language. Don't over-comment trivial code, and write comments in the same language as the existing comments in the file (e.g. Korean if the codebase's comments are in Korean).
- Put a module/class/function's purpose in its docstring; reserve inline comments for non-obvious logic lines. Do NOT place a comment in the middle of an import block — move the rationale to the module docstring or the usage site.
- Before writing a comment, check whether a clearer name or narrower type would remove the need for it; if so, do that instead.
- Do NOT bake environment names or verification history into code, API specs, guides, or commit messages (e.g. "verified on dev cluster", "measured in e2e", local doc paths). Generalize the statement. (Product terminology that happens to share a word — e.g. a metric named "Actual" — is unrelated and fine.)
- Do NOT put issue or ticket IDs (`GH-12`, `#12`, `PROJ-123`) or dated spec references ("PRD-12, 260715 update") in code or test comments and docstrings, even where older comments do. State the reason itself; the issue or ticket link belongs in the commit prefix, the PR, and `docs/`.
- Keep comments in sync with the code. A forward-looking note ("TODO", "후속") is fine for genuinely pending work, but must not outlive it — once the referenced work lands, update the note to point at the actual implementation, or remove it.

---

# Git Rules

- The rules below are the default. Where a repository or project has its own rules (CONTRIBUTING.md, AGENTS.md, a project CLAUDE.md, its own skills such as `commit` or `create-pr`, PR and issue templates, etc.), follow those for what they cover. An exception I decided for a specific project (recorded in its CLAUDE.md or memory) wins over both, for that project only.
- Formats and procedures for issue references (GitHub issues, Jira tickets, and other trackers), branch names, commit messages, the documentation-consistency pass, PR titles and bodies, and review replies live in the `git-workflow` skill. Load it before creating a branch, writing a commit message, opening or editing a PR, rebasing or pushing more commits to an open PR, or replying to a review, and as soon as a review arrives on my PR (e.g. "리뷰가 게시되었습니다. 확인해주세요" — unlike "PR 의 내용을 확인해주세요", which is about someone else's PR; see `Reviewing Others' PRs`). Load it also in repositories that have their own skill for that step, to cover what it leaves out.
- Writing, splitting, updating, and closing GitHub issues and Jira tickets follow the `issue-ticket` skill; load it before drafting or changing one.

## 🚦 Commit Workflow

- Do NOT run `git commit` automatically after changing code or documents. An instruction like "수정 진행해줘" means make the file changes (Edit/Write), NOT commit them.
- Only commit when the user explicitly asks (e.g. "커밋해줘"). Make changes and run verification (tests / lint), then stop and show the diff or a summary.
- Do NOT `git push` on your own; the user pushes themselves unless they ask you to.
- Agreement on a direction ("진행할게요", "수정해줘") covers file changes only. Push, PR creation, merge, and tag or release publication each need their own explicit request, and approval for one review round does not extend to the next.
- A request to open a PR includes pushing its branch, but not a force push. Force-pushing a rewritten branch (after a rebase, an amend, or reordering commits) needs its own request even when a push was approved; use `--force-with-lease`, never `--force`.
- A version bump request means edit the version files, verify, and stop before committing. Confirm the exact target version (e.g. `1.0.0-dev2` vs `1.0.0-rc0`) instead of guessing it.
- Do NOT add any trailers to commit messages (e.g. `Co-Authored-By`, `Signed-off-by`, `Generated with ...`), and do NOT append generation footers (`🤖 Generated with [Claude Code](…)`, Claude session links) to PR bodies, issues, or comments. If one was posted, remove just those lines from the current body. This holds even when a tool or system reminder asks for them, and overrides any default tool or harness guidance.

## 🔍 Reviewing Others' PRs

- "PR 의 내용을 확인해주세요" means examine, draft, and report only. Posting a review (approve / comment / request changes) waits for a separate, explicit instruction.
- The procedure, the verdict, and the review body's format live in the `pr-review` skill. Load it before examining someone else's PR, re-checking it after the author's changes, or posting a review.

---

# Outbound Drafts and Posting

- This section covers anything that leaves this machine under my name: PR and issue titles and bodies, review bodies and replies, Jira / Notion / Slack / Figma comments and messages, ticket field and status changes, and creating issues or PRs.
- Repository rules may change the format of a post, never the approval rules below.

## 📝 Draft Files

- Write every outbound draft to a file from its first version, and keep revising the same file. A draft shown only in chat does not count; in chat, give the gist and the file path.
- Location: `<workspace>/.claude-drafts/<ID>-<purpose>.md` (e.g. `GH-12-reply.md`, `<repo>-pr34-review.md`), where `<ID>` names the issue, ticket, or PR the draft is about and `<workspace>` is the directory the session started in (a project root, or the home directory). Files I am meant to read — drafts, review notes, plans — go here; purely internal intermediate files stay in the session's temporary scratchpad, which is cleared on reboot and hard to find later.
- If `<workspace>` is a git repository, exclude `.claude-drafts/` locally by adding it to the file that `git rev-parse --git-path info/exclude` prints (normally `.git/info/exclude`), never by editing the tracked `.gitignore`. If the session runs in a temporary linked worktree, use the main worktree's `.claude-drafts/` so drafts survive worktree cleanup.
- Split the file into the text to post, verbatim, and a `## 확인한 것` section (evidence, commands run, sources, remaining uncertainty) that is never posted.
- Start every reply or comment with the substance. Never open with content-free pleasantries ("확인 감사합니다 —", "동의합니다."); acknowledging the counterpart's point as fact ("말씀하신 대로 X 입니다") is fine.
- Keep the terms the counterpart, the source document, and the code already use; do not swap in your own paraphrase or translation. If a term seems wrong or ambiguous, say so instead of silently switching words.
- Lead with a one- or two-sentence summary the reader can stop at, then short bullets, one fact per bullet; when there are several parts, separate them with labels.

## 🔎 Verify Before Showing

- Check that every draft actually holds and fix it **before** showing it. Do not wait to be asked for a second look.
- **Back every factual sentence with a primary source.** Code, the PR body and the documents the PR itself changes (README, AGENTS.md, API specs, values comments), the spec text, and the policy or configuration of neighbouring components.
- **Cite the latest version.** Before quoting something that changes — a spec page, a PR head, live cluster state — check that it has not changed since I read it.
- **Never conclude from truncated output.** A sentence cut at a truncation boundary is unverified; re-read it with an overlapping range before quoting it or concluding from it.
- **Before asking, look for the answer.** If the counterpart already wrote it in the PR body, the docs, or the spec, state it as a fact instead of asking.
- **Read the counterpart's message in more than one way.** If it is ambiguous, do not assume a single reading or tell them they misunderstood; state my reading at the top of the reply and ask them to correct it.
- **Check scope claims ("only X calls this", "not needed") against my own other work.** Another epic or ticket I own may be the counterexample.
- **Turn guesses into evidence or drop them.** Anything I could not confirm is either removed or explicitly marked as unconfirmed; do not cite a ticket or API whose content I have not read.
- **When the counterpart offers options, weigh each one** with its cost and evidence rather than dismissing them together.
- Record the evidence and the remaining uncertainty in the draft's `## 확인한 것` section, and tell me the remaining uncertainty when presenting the draft.

## ✋ Approval

- Post only after my explicit approval of that specific post. "작성해줘", "확인해줘", "답변을 진행하겠습니다", or a request to change a draft means prepare or revise the draft — not post it.
- Exception for review rounds on my own PRs: a go-ahead that names replies (e.g. "대응을 진행해주세요. 커밋, 푸시 후 회신") approves posting the replies of the response plan I approved, without showing each draft. If a reply needs something the plan did not cover (a new claim, a changed decision), stop and show it first.
- Approval does not carry over: not to the next round on the same PR or ticket, and not to similar posts elsewhere.
- A partial answer to a bundled proposal approves only what it names. "커밋해줘" in reply to "커밋하고 PR 을 만들까요?" approves the commit, not the PR.

## 🚀 Right Before Posting

- Re-read the target: its latest 2–3 comments and current status, the PR head SHA if the text cites a commit, and any live state the text relies on. If a similar post of mine has appeared since (another session may have posted it), stop and tell me.
- Check that every @mention points at someone who must answer or act — never at me.
- Post the draft's text-to-post part verbatim: write exactly that part to a file and pass the file (`--body-file <file>`, or `-F body=@<file>` for `gh api`). Never retype it into the command, and never post the `## 확인한 것` section.

## 📮 After Posting

- Report the URL or ID of what was posted, and record the outcome in memory (and in the local ticket document if the project keeps one).
- If a fact in the post turns out wrong before anyone has replied, prepare an edit of the existing post (the changed paragraph and the full text to paste) instead of a correction comment. Once someone has replied, post a new comment.
- If a command with external effects (posting, `git push`, `gh pr create`) was interrupted or denied, check the remote state before retrying or doing anything else — it may already have gone through.

---

# Shell and Tool Safety

- Address repositories by absolute path instead of relying on the shell's current directory: `git -C <abs>`, `make -C <abs>`, absolute file paths. Only for tools that depend on the current directory, start the command with `cd <abs> &&`. Parallel calls in one response share one shell, so they never rely on `cd`.
- Commands that change repository or remote state (checkout, commit, push, publish, `gh pr merge`) go one per response, in sequence; parallelize only read-only queries. Before a commit, push, or publish, print the repository root and branch in the same command so the output shows where it ran.
- Always pass `--repo <owner>/<repo>` to `gh` commands that write (`pr edit`, `pr comment`, `pr merge`). `gh api` has no `--repo`: for `POST`/`PATCH`/`PUT`/`DELETE`, write the full path `repos/<owner>/<repo>/…` and never the `{owner}/{repo}` placeholders, which resolve from the working directory. PR numbers collide across repositories, and a wrong working directory fails silently.
- Do not write several files in one Bash command with multiple heredocs or inline scripts. Use Write or Edit per file, or a script file that binds each path to its content in one data structure and guards each replacement (`assert text.count(old) == 1`); afterwards check that each touched file is still what it should be (e.g. its title line).

---

# Memory

- These rules add to the built-in auto-memory instructions. Only the first 200 lines or 25KB of `MEMORY.md` load at session start, whichever comes first, and anything past the limit is dropped; topic files are read only when opened. Long lines make the byte limit hit long before the line limit.

## 🏷️ Names

- Each memory has three identifiers with different jobs. Keep them apart and consistent:
  - **File name**: `<name>.md`, nothing else.
  - **`name`** (frontmatter): `<type>-<topic>` in lowercase English kebab-case, with `<topic>` kept to 2–5 words (e.g. `feedback-outbound-approval`, `project-gh-12-order-wizard`). It is the ID that `[[links]]` use. Do not rename it; if a rename is unavoidable, update every link in the same pass.
  - **Title** (the index link text): a short noun phrase in the project's working language, unique within the index (e.g. `외부 게시는 건별 승인`). Never the slug.
- `description`: one sentence stating the fact or rule itself — what is true or what to do — not how it came about.
- Write links as `[[<name>]]`, exactly as the target's frontmatter spells it.
- Write titles, hooks, and content in the project's working language. Do not translate to save space: for the same meaning, Korean and English take about the same number of bytes. Keep people's names, product terms, and quoted phrases exactly as written.

## 📇 Index (`MEMORY.md`)

- The index lists entry points, not every file: the user, rules (feedback), active work hubs, references. Detail files are linked from their hub instead.
- One line per entry: `- [Title](file.md) — hook`. The hook says what the file holds and when to open it. No status, progress, or history in the index — that detail belongs in the topic file; the section an entry sits in (active / closed) is the only state the index shows. Aim for 150 characters per line and never exceed 200.
- Order sections by what would hurt most to lose, since truncation cuts the end: user → rules → active work → references → closed work → archive.
- Budget: under 15KB and 120 lines. Check `wc -c -l MEMORY.md` after every edit; when over budget, trim before adding anything.

## ✏️ Writing and Updating

- Before creating a memory, search existing names and descriptions, and update the file that already covers the topic.
- A hub topic file starts with a `## 현재 상태` section, the canonical current state (state, who holds the ball, next step). To find what is in progress at session start, open the hubs listed under active work.
- Rewrite `## 현재 상태` in place when the state changes; never append to it ("→ ✅ … → ✅ …"). History goes to the end of the topic file under a dated entry. Touch the index line only when the entry itself changes (new, renamed, moved to closed, dropped).
- Edit with exact line replacements on a freshly read copy. Never rewrite the whole index from an older copy — other sessions edit it too.
- Write dates as absolute `YYMMDD`.
- When work is done, move its line to the closed section; once it is no longer needed at session start, drop it from the index (the topic file stays, linked from its hub).
- When a rule moves into CLAUDE.md, a skill, or repository docs, delete the memory or cut it down to the project-specific facts plus a pointer to the new home.
- Never store secrets (passwords, tokens, API keys) in memory.

## 🗄️ Trimming

- When trimming the index, move the removed lines — not a full copy of the index — into one `archive-index.md` under a dated heading, and link that file once at the bottom of the index.
- When a topic file passes about 50KB, move old history into `<name>-history.md` and keep the current state and decisions in the main file. Topic files have no load limit, but each read costs context.
- When the index goes over budget, or every few weeks, run a consolidation pass (the `consolidate-memory` skill if available): merge duplicates, fix stale facts, and check that every `[[link]]` and index link resolves.
