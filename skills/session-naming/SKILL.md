---
name: session-naming
description: Name or rename a Claude Code session to match the user's convention (an issue or epic key, the epic's spec ID if it has one, a Title Case feature name, and optional story labels), reading sibling sessions' titles from their transcripts. Use when the user asks to name, rename, or title a session, or to match other sessions' naming format (e.g. "세션 이름 정해줘", "세션 이름 바꿔줘").
argument-hint: "[issue-key] [feature name]"
---

# Session Naming

A session name is what the user scans in the sidebar and the `/resume` picker, and what `claude --resume <name>` matches exactly. Keep it short, unique within the project and its worktrees, and in the same format as the sibling sessions.

A naming rule in the project's CLAUDE.md or memory wins over this skill for that project.

## 🔎 Discovery (finding existing session names)

- Session titles live in the transcript files, not in a separate index. Each session is a JSONL at `~/.claude/projects/<project>/<session-id>.jsonl`, where `<project>` is the working directory path with every character other than a letter or digit replaced by `-` (e.g. `/Users/me/app2.0` → `-Users-me-app2-0`; a converted name over 200 characters is cut and gets a hash). If unsure, list that directory and match.
- Sessions started in another worktree of the repository sit in that worktree's own project directory: encode each path `git worktree list` prints the same way and read those directories too.
- Two record types carry the title. Each is written many times, and the **last** occurrence in the file is the current value:
  - `{"type":"custom-title","customTitle":"…","sessionId":"…"}` — a name someone set (`/rename`, `claude -n`, the desktop app, Remote Control, or a SessionStart hook).
  - `{"type":"ai-title", ...}` — field `aiTitle`. A generated summary of the first prompt, used when no custom title is set. Do not infer the convention from it.
- Read only the title lines, not whole transcripts: `for f in <dir>/*.jsonl; do grep -o '"customTitle":"[^"]*"' "$f" | tail -1; done`. Do NOT rely on the first user prompt — that only becomes the generated title.
- Transcripts are deleted after 30 days by default (`cleanupPeriodDays`), so few siblings may remain. In the desktop app, also list sessions with the `list_sessions` tool (load it with ToolSearch if it is deferred), archived ones included; the list shows their titles.
- Learn the project's parts — key prefix, spec ID form, story labels — from custom titles that have the `KEY: Name` shape. A free-form one (e.g. `PRD-12 작업`) is a working title waiting for a real name, not a format to copy. If no sibling has such a title, use the format below as it is.

## 🏷️ Naming Rules

- Format: `<ISSUE_KEY>: <Feature Name> (Story <labels>)`
  - `<ISSUE_KEY>`: the key in the form commit and PR titles use (GitHub `GH-123`, Jira `PROJ-123`, other trackers in the form they link). Sibling titles show the project's key prefix; the key itself comes from the work — the skill's arguments, the user's request, the current branch, or the project's memory or CLAUDE.md — and wins over a sibling when they differ. If the tracker or the key is still unclear, load `git-workflow` (Issue References).
  - `<Feature Name>`: a Title Case noun phrase for the feature (`User Authentication`), or `Fix <Problem>` for a bug fix. Take it from the issue's title (the spec's title for epic-level work), in English and cut down to a short phrase. Keep acronyms and product names as they are written (`GraphQL API`, `macOS Support`).
  - `(Story <labels>)`: optional, in both forms; add it only when the session covers some of the spec's user stories, not all of them. Write the labels as the spec writes them, joined with `·`: `(Story A·B)`, `(Story 3)`.
- **Epic-level work**: when the session covers one epic — several tasks or PRs under it — rather than a single task, use the epic's key (in open source, often the tracking issue). If a spec document with its own ID defines that epic — a PRD in a company, or a proposal such as an RFC, KEP, or PEP in open source — put the spec ID right after the colon, written the way the project writes it (`PRD-12`, `KEP-1234`, `RFC 1234`): `<EPIC_KEY>: <SPEC_ID> <Feature Name> (Story <labels>)`, with the spec ID and story labels only when they exist. Look for the epic key and its spec ID together in the epic ticket or the project's memory.
- **Not tied to one issue**:
  - No issue: put the project's name where the key goes, as the project writes it (`MyApp`, not the directory name `my-app`). If the work clearly belongs to an issue you cannot identify, ask instead.
  - Reviewing someone else's PR: `<Project>: PR 45 Review`. The review is not your own work item, so do not lead with the issue key the PR points to.
  - Release or version bump: `<Project>: 2.6.0 Release`, since such work conventionally has no issue of its own.
  - Several issues: the epic if they share one (epic-level work above), otherwise the main issue's key.
- Write the name in English, as a short phrase rather than a sentence; aim for about 50 characters.
- Examples:
  - `PROJ-123: User Authentication (Story A·B)`
  - `PROJ-100: PRD-12 Notification Center` (a Jira epic defined by a PRD)
  - `GH-4321: RFC 1234 Config File Reloading` (a GitHub tracking issue for an RFC)
  - `GH-123: Fix Login Redirect Loop`
  - `MyApp: Onboarding Flow Redesign` (no issue)
  - `MyApp: PR 45 Review` (someone else's PR)

## ↔️ Unique and Current

- `claude --resume <name>` and `/resume <name>` look for an exact match across the repository and its worktrees. With two sessions of the same name, the CLI opens the picker and `/resume` reports an error. A desktop-app session resumes from the app's session list instead; keep its name unique there too. If a sibling already has the name, add what tells this session apart (story labels, the PR, the phase) rather than a counter.
- A name should change when the scope does: a working title such as "PRD-12 작업" once the epic is known, or after `/clear` starts different work, since the new session keeps a name set with `/rename` or `-n`. If you notice this while this skill is loaded, suggest the new name; do not rename on your own.
- Claude Code cuts names at 200 characters and turns control or invisible characters into spaces; the aim of about 50 characters keeps names well below that.

## ✅ Applying the Name

- If the skill was invoked with arguments (e.g. `/session-naming PROJ-123`), use them as the key and the feature name, and work out only what is missing; a spec ID may follow the key. If the arguments already form a full name, check it against these rules and for uniqueness, then use it.
- When the key and the feature are clear, apply the name and tell the user what it is. When more than one key fits, offer one or two candidates in plain text and apply the one the user picks.
- Desktop app: set the name with the `set_session_title` tool (session `self`; load it with ToolSearch if it is deferred). Replacing a title the user set asks them to approve.
- CLI: built-in commands are not available to Claude, so give the user the exact line to run: `/rename <name>` for this session, or `claude -n "<name>"` when starting a new one. Do not rename the running session from a shell with `claude -p --resume`: two processes writing one transcript can lose messages.
