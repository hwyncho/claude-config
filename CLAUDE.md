# Maintaining claude-config

This repository is the source of truth for my global Claude Code rules and personal skills. These rules apply to every change in it.

## Source of Truth and Layout

| Repository | Installed as | Loaded |
| --- | --- | --- |
| `global/rules.md` | `~/.claude/CLAUDE.md` | every session, as user instructions |
| `skills/<name>/` | `~/.claude/skills/<name>` | the description always, the body when the skill is used |
| `scripts/`, `README.md`, `CLAUDE.md`, `LICENSE` | not installed | `CLAUDE.md` only in sessions in this repository |

- Edit the files here, never through `~/.claude`. Once installed, `~/.claude/CLAUDE.md` and `~/.claude/skills/<name>` are links into this checkout; Claude Code refuses to write through the file link and asks before writing through a skill link, and both messages name the path here.
- Whatever is checked out is live: on an installed machine, switching branches or pulling changes the rules and skills of every session on that machine.
- The global rules are `global/rules.md`, not `global/CLAUDE.md`: a `CLAUDE.md` in a subfolder loads as project instructions once a session reads a file in that folder, so sessions here would load the global rules twice.
- Skills live in `skills/` at the root, not in `.claude/skills/`: a project skills folder would list each installed skill twice in sessions here.

## Applying Changes

- Edits to existing files need no install step. After adding, renaming, or removing a skill, the links need `scripts/install.sh --apply`.
- Run `scripts/install.sh --apply` only when asked. Show the plan (`scripts/install.sh`, which changes nothing) first; `--apply` backs up whatever it replaces.
- Confirm with `scripts/install.sh --check`.

## Public Repository

- Never commit company, product, team, people, or environment names, internal hosts or URLs, email addresses, or real ticket numbers. Use generic examples: `PROJ-123`, `GH-12`, `MyApp`.
- History is public too. A value committed once stays in the history after a later commit removes it, so check before committing. The same holds for commit messages, branch names, and PR text.
- Project-specific facts belong in that project's CLAUDE.md or memory. A skill says how to find them, not what they are.
- `scripts/check.py` also blocks terms listed in a denylist outside this repository, so the list itself never lands here: `~/.config/claude-config/denylist.txt`, or the file `CLAUDE_CONFIG_DENYLIST` names. One term per line, matched case-insensitively on word boundaries; `#` starts a comment, and a `re:` prefix makes the rest of the line a regular expression.

## Rules vs Skills

- Global rules (loaded in every session): short invariants whose violation is hard to undo in any task.
- Skills (loaded when used): procedures, templates, checklists, and phrasing.

## Skill Writing Rules

1. A skill finishes its own work alone. Rules it must follow sit in its own body or its own `references/`.
2. The global rules hold only rules that apply outside any one skill's work: safety boundaries, every outbound post, conventions across all code. Skills point at them by section name and do not restate them. Two skills sharing a rule is not by itself a reason to move it there.
3. A skill names another skill in two cases only: a boundary (in the description and the opening paragraph, on both sides) and a conditional dependency (the condition plus a section name, e.g. "If …, load `git-workflow` (Issue References)").
4. Never point at another skill's files (`references/…`) or with an `@` link.
5. A fact that fits in one line is written in the skill's own words.
6. When renaming a skill or a section, or moving a rule, grep `global/` and `skills/` and fix every reference in the same change.
7. One rule, one place. When the global rules leave a topic to a skill, they say so in one line ("X lives in the `skill` skill").
8. If a rule must hold and can be checked mechanically, first see whether a setting or a hook can enforce it.
9. When sharing a skill outside this repository, replace sentences that point at the global rules with the content they need or with the other side's rules, and drop personal preferences.

## Content Conventions

- Skill bodies are in English. Korean appears only where the user reads it as written: example posts and the section names of drafts.
- No hard wraps in Markdown: one sentence per line, and only code blocks, tables, and lists keep their structure.
- Two single tildes on one line render as strikethrough. Write ranges with an en dash (`AC-6–20`) and keep an approximation tilde to one per line.
- The global rules' `Code Comments` section applies to these files as well: no issue IDs, dated spec references, environment names, or verification history.

## Size Limits

- Global rules: under 200 lines.
- A skill's `description` plus `when_to_use`: at most 1,536 characters, the length the skill listing keeps.
- `SKILL.md`: at most 5,000 tokens. After compaction Claude Code re-attaches up to 5,000 tokens of each skill in use, 25,000 in all, and drops the rest. Move detail into `references/` before a `SKILL.md` reaches the limit.
- `scripts/check.py` checks the first two. Measure tokens by hand, outside this repository: run `claude -p "/context" --append-system-prompt-file <file>` and subtract the System prompt figure of a plain `claude -p "/context"` run (about 3k).
- Several skills are close to the limit; measure after any change that grows a `SKILL.md`.

## Paired Sections

- `pr-review` and `self-review` each keep their own `Focus Areas` on purpose (rule 1). When changing one, compare the other and decide whether it needs the same change.

## Verification

- After every change, run `python3 scripts/check.py`. It exits 1 on errors. Read the `info` lines too: they point at sentences repeated across files and one-sided boundary sentences, which may be deliberate.
- After changing a `description`, check skill selection: run representative requests in fresh sessions, including requests that belong to a neighbouring skill, and confirm which skill each one loads.
- After changing a procedure, run the scenarios it affects in a test session and read the transcript.
- A headless session cannot approve permission prompts, so a denied tool call there is a limit of the test, not a failure of the skill.
- Run test sessions outside this repository and outside any session scratchpad. Sessions started here also read this repository's auto memory, and Claude Code does not load a `CLAUDE.md` that sits in, or links into, a session scratchpad.
- To test an install without touching `~/.claude`, point `CLAUDE_CONFIG_DIR` and `CLAUDE_CONFIG_BACKUP_DIR` at throwaway folders. `claude -p "/context all" --output-format stream-json --verbose` lists the loaded memory files (`context_usage.memory_files`) and skills without a login.
- After changing `scripts/install.sh`, run `bash -n` and `shellcheck`, then the plan, `--apply`, `--check` cycle against throwaway folders. It must run on bash 3.2, the macOS default.

## Git

- Follow the `git-workflow` skill. Branch from `main` and merge through a pull request.
- Run `python3 scripts/check.py` before every commit.
