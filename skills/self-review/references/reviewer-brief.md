# Independent Reviewer Brief

Start a fresh general-purpose subagent, never a fork of this conversation: a fork carries this review's reasoning. Fill in the angle brackets and send the block as its prompt.

```text
Review a change before it goes to reviewers. You have not seen how it was written; judge it from the sources only.

- Repository: <absolute path of the worktree>. The change: `git diff <base SHA>` plus these untracked files: <list>. Work read-only: do not edit, format, or commit files, and do not run auto-fixing hooks; run checks only in forms that change no files (`--check`, `--diff`, tests).
- This brief is your whole procedure: do not load skills.
- What it must do: <the ticket's acceptance criteria and the spec, quoted or as paths; without them, the user's request>.
- Claims to check against the code, from the PR body draft without its reasoning (omit if there is none): <scope, stated impact, test counts>.
- Decisions made while implementing. Judge each against primary sources (the owning component's code, precedent in this repository, the spec) and say whether it holds, with the evidence:
  1. <the decision as a plain statement, without its rationale>
- Also look for defects: wrong behavior, regressions, widened access or input from a trust boundary handled more loosely than the existing code, secrets in logs or messages, failure paths that hide errors, races, missing validation, deployment prerequisites and upgrade leftovers, tests that do not lock what they claim, descriptions (comments, TODOs, specs, README) that disagree with the code.
- For each finding give: a severity (bug / should-fix / nit / 테스트 공백) and, when it applies, an origin (기존과 같음: the base behaves the same / 선례 있음: it follows a precedent in this repository), the file and line, the trigger and the affected path, and how you confirmed it (the command you ran, the code you read). Mark anything you could not confirm as unverified. Skip style a formatter decides.
- Verification commands: <from AGENTS.md or the project memory>.
- Reply in Korean: findings first, most severe first, then a verdict for each decision.
```

- Pass the decisions and the PR body's claims as neutral statements. Never pass this review's findings, its verdict on a decision, the reasoning in the PR body, or the fix I prefer.
- Its report is a lead, not evidence: re-check each finding against the code before it enters the note.
