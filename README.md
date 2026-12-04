# claude-config

Personal Claude Code configuration: global CLAUDE.md rules and custom skills, symlinked into ~/.claude.

## What's inside

| Item | Installed as | What it covers |
| --- | --- | --- |
| `global/rules.md` | `~/.claude/CLAUDE.md` | Global rules loaded in every session: conversation, code style and comments, Git, outbound drafts and posting, shell safety, memory |
| `skills/git-workflow` | `~/.claude/skills/git-workflow` | Issue references, branch names, commit messages, PR titles and bodies, replies to reviews on your own PR |
| `skills/issue-ticket` | `~/.claude/skills/issue-ticket` | Drafting, splitting, updating, and closing GitHub issues and Jira tickets, with default templates for projects that have none |
| `skills/pr-review` | `~/.claude/skills/pr-review` | Reviewing someone else's PR: examine it, propose a verdict, draft the review, post it when told to |
| `skills/prd-review` | `~/.claude/skills/prd-review` | Reviewing a PRD or product spec as a developer: compare it with the current system, list what must be built and decided before development, answer its developer questions, compare it with designs, judge reported behavior by it, draft the replies |
| `skills/self-review` | `~/.claude/skills/self-review` | Reviewing your own change before it goes to reviewers |
| `skills/session-naming` | `~/.claude/skills/session-naming` | Naming Claude Code sessions in one format |

## Layout

```
claude-config/
├── README.md
├── CLAUDE.md          # maintenance rules for this repository (not installed)
├── LICENSE
├── global/
│   └── rules.md       # -> ~/.claude/CLAUDE.md
├── skills/
│   └── <name>/        # -> ~/.claude/skills/<name>
│       ├── SKILL.md
│       └── references/
└── scripts/
    ├── install.sh     # link, check, back up
    └── check.py       # static checks, including public-repository hygiene
```

## Install

Requirements: Claude Code, git, bash, and python3 (for `scripts/check.py`). Tested on macOS; the scripts use only commands that also exist on Linux.

```bash
git clone https://github.com/hwyncho/claude-config.git
cd claude-config
scripts/install.sh           # show what would change; changes nothing
scripts/install.sh --apply   # back up what is in the way, then link
scripts/install.sh --check   # verify the links; exits 1 if anything drifted
```

What `--apply` does:

- Links each item to this checkout, wherever you cloned it.
- Moves an existing `~/.claude/CLAUDE.md` or skill folder of the same name to `~/.claude-config-backup/<YYMMDD-HHMMSS>/` first, even when its content is identical.
- Stops without changing anything if a target is already a link to somewhere else.
- Removes links to skills that are gone from this checkout.
- Leaves other skills, and the desktop app's `~/.claude/skills/synced/`, alone.

`CLAUDE_CONFIG_DIR` changes the config directory (default `~/.claude`), and `CLAUDE_CONFIG_BACKUP_DIR` the backup directory (default `~/.claude-config-backup`).

## Update and rollback

The installed items are links into the clone, so whatever the checkout holds is what every session on the machine uses. `git pull` or switching branches updates the rules and skills with no install step. Run `scripts/install.sh --apply` again only after a pull that adds, renames, or removes a skill.

To roll back, run these from the clone. The first command removes the links that point into it; the others put the backed-up files back. The earliest backup holds what was there before the first install; skip a `mv` whose source is not in the backup. If you installed with `CLAUDE_CONFIG_DIR` or `CLAUDE_CONFIG_BACKUP_DIR`, use those directories in place of `~/.claude` and `~/.claude-config-backup`.

```bash
find ~/.claude/CLAUDE.md ~/.claude/skills -maxdepth 1 -type l -lname "$(pwd -P)/*" -print -delete
```

```bash
backup=~/.claude-config-backup/<YYMMDD-HHMMSS>
mv "$backup/CLAUDE.md" ~/.claude/
mv "$backup"/skills/* ~/.claude/skills/
```

## Notes

- This is a personal configuration. The rules hold personal preferences, such as replying in Korean and asking for approval before every commit and post. Fork it and edit them before using it as your own.
- [Cowork](https://claude.com/product/cowork) sessions skip a `~/.claude/CLAUDE.md` that is a symlink ([docs](https://code.claude.com/docs/en/memory.md)), so the global rules do not load there.

## Maintenance

Rules for changing this repository are in [CLAUDE.md](CLAUDE.md), which Claude Code loads when it runs here. Run `python3 scripts/check.py` before committing.

## License

[MIT](LICENSE)
