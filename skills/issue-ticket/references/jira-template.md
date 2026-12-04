# Default Jira Ticket Templates

For a Jira project without its own ticket template, and for other trackers without one. Use the Task template for features, enhancements, and tech debt, and the Bug template for a defect. Drop any section that would say nothing; `(Optional)` marks the ones often left out. Drop `(Optional)` from the heading of a section you fill. Add the skill's extra sections that the template lacks when they have content. Keep every section name in English, the added ones included, and write the content in the project's working language.

## Task

```markdown
# [<KEY>] <Title phrased as an action>

- **링크**: <ticket URL>
- **Type**: <the project's issue type, e.g. Task or Story>
- **Status**: <the project's first status, e.g. Open>
- **Priority**: ...
- **Parent**: <KEY> <epic or story title>
- **Depends on**: <KEY>

## Summary

1–2 plain sentences: what changes, why, and who it affects.

## Problem / Motivation

The user's situation today, its limitation, and why it is worth doing now.

## Proposed approach

- What users will see and do after the change.

## Design (Optional)

- Links to designs, including empty and error states.

## Alternatives considered

- <Option>: why it was not chosen.

## Scope

**In scope**

- [ ] What this ticket delivers.

**Out of scope**

- What it leaves out on purpose, and where that goes instead.

## Acceptance criteria

- [ ] An observable result with the value to check
- [ ] …

## How to verify (Optional)

- The environment, account, data, and steps QA uses to check the criteria.

## Risks & trade-offs

- The downsides and the hard parts of the chosen approach.

## Implementation notes

- How it is built: components, data, APIs.

## References

- Code, related tickets and PRs, specs, external documents.
```

## Bug

```markdown
# [<KEY>] <Symptom and where it happens>

- **링크**: <ticket URL>
- **Type**: Bug
- **Status**: <the project's first status, e.g. Open>
- **Priority**: ...
- **Parent**: <KEY> <epic or story title>
- **Affects version**: <version or build where it was found>
- **Environment**: <environment, browser or device, account role>
- **Reproducibility**: Always / 2 of 8 tries / Not reproduced yet
- **Component**: <product area>

## Summary

One plain sentence: what goes wrong, where, and for whom. Not the fix.

## Pre-conditions

- The state needed before the steps: account and role, data, settings.

## Steps to reproduce

1. The menu path and actions, from a known screen, that anyone can follow.

## Expected result

What should happen.

## Actual result

What happens instead, with the exact error message. Screenshots or recordings are attached.

## Impact

- Who is affected, any workaround, and whether it worked in an earlier version.

## Acceptance criteria (Optional)

- [ ] Beyond the expected result: related flows that must still work.

## Notes (Optional)

- Further observations: logs, network responses, related tickets. Facts only.

## Suspected cause (Optional)

- A cause not yet confirmed, marked as a guess and kept apart from the observations above.

## References

- Related tickets and PRs, logs, specs.
```

## ✍️ What Each Section Holds

The sections run from what everyone reads to what only developers need. Planners, designers, and QA read everything above Implementation notes in a task and everything above Suspected cause in a bug; those two sections are for developers, and References is for everyone.

| Section | Write | Main readers | Leave out |
| --- | --- | --- | --- |
| Summary | What changes (or goes wrong, where, and for whom), why, in plain words | Everyone | Code names, file paths, the fix |
| Problem / Motivation | The user's situation today and why now | Planners, designers | The solution |
| Proposed approach | What users will see and do after the change | Planners, designers, QA | How it is built |
| Design | Design links and states | Designers, frontend | Copies of the design |
| Scope | In scope as checkboxes, ticked as the work lands; Out of scope with where each item goes instead | Everyone | |
| Acceptance criteria | Observable results with the values to check; Given/When/Then for a flow of steps | QA, planners | "Works", internal steps |
| How to verify | Environment, account, data, and steps for QA | QA | |
| Alternatives considered, Risks & trade-offs | Options and costs, in words a planner can weigh | Planners, developers | |
| Implementation notes | How it is built: components, data, APIs | Developers | |
| Pre-conditions, Steps to reproduce, Expected result, Actual result, Impact, Notes | What was observed, as observed: the state before the steps, steps anyone can follow, the exact message, who is affected, any workaround, whether it worked before | QA, everyone | Guesses about the cause |
| Suspected cause | A cause not yet confirmed, marked as a guess | Developers | |
| References | Links to code, related tickets and PRs, specs, and logs | Everyone | Pasted copies |

- **Metadata lines** belong to a local ticket document or a draft. The `링크` line appears once the ticket exists in Jira. Posted to Jira, the title goes to the summary (without the key) and the lines' values to the fields. A dependency becomes an issue link in Jira; a PR links itself through the key in its title or branch, so no PR line is needed.
- **Lines**: Type, Status, and Priority always; Parent and Depends on when there is one; and the fields the project's tickets carry, such as Fix version, Story Points, Sprint, Assignee, or Labels. Type is the project's issue type; a kind of work (feature, enhancement, tech debt) goes in Labels or a project field, and only where the project uses one. Leave out a line with nothing to say. A line holds its value only: no note of when or why it changed, who set it, or where to read more. A value not decided yet is the working language's word for it alone (`미정`), and what is undecided goes in Open questions; posted to Jira, that field stays empty.
- **Bug lines**: Affects version and Environment go to Jira's Affects versions and Environment fields. Reproducibility and Component go to the project's fields when it has them (a product-area field may carry another name); without such a field, keep them as lines in the draft and put them in the body when posting.
- **Known cause**: a bug whose cause and fix are known when it is written, often one a developer found, keeps Summary through Impact for what was observed, then continues with the Task template's Proposed approach, Alternatives considered, Scope, Acceptance criteria, and Risks & trade-offs in place of Suspected cause, stating the cause as confirmed.
- **Status words**: the project's status names (e.g. Open, In Progress, Done), as the word alone: no note in parentheses, no emoji, and nothing about syncing copies.
- **Length**: sibling tickets are the measure; most tasks run 60–90 lines and most bugs 40–60.
