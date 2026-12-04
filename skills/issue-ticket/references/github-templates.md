# Default GitHub Issue Templates

For a repository without `.github/ISSUE_TEMPLATE/`. Pick one by the kind of work and fill its body (everything after the front matter), replacing each guidance comment with the content. Drop any section that would say nothing; `(Optional)` marks the ones often left out. Drop `(Optional)` from the heading of a section you fill. Add the skill's extra sections that the template lacks when they have content. Keep every section name in English, the added ones included, and write the content in the project's working language.

| Template | Label | Use for |
| --- | --- | --- |
| Feature | `feature` | A new feature |
| Enhancement | `enhancement` | A change or improvement to an existing feature |
| Bug Fix | `bug` | A defect, or behavior that differs from what is expected |

- A repository without these templates often lacks their labels too: pass only the labels it has (`github.md`), and ask before creating one, since that changes the repository.
- Feature: keep only the Tasks categories the change touches, and add others the project has (e.g. Infrastructure, Tests).
- Each block is a complete template file, front matter included. Adding them to a repository's `.github/ISSUE_TEMPLATE/` (with a `config.yml` of `blank_issues_enabled: true`) changes the repository: only when asked.

## ✍️ What Each Section Holds

The sections run from what everyone reads to what only developers need. Planners, designers, and QA can stop at the developer sections (Tasks, or Suspected cause in a bug).

| Section | Write | Main readers | Leave out |
| --- | --- | --- | --- |
| Overview, Summary | One or two plain sentences: what changes (or goes wrong, where, and for whom) and why | Everyone | Code names, file paths, the fix |
| Background, Current behavior | Who runs into what, in which situation, and why it matters now | Planners, designers | The solution |
| Requirements, Proposed change | What users can see and do afterwards, one item per line | Planners, designers, QA | How it is built |
| Expected outcome | The benefit for users or the team, with numbers where possible | Planners | How it is built |
| Design | Links to designs or screenshots, including empty, loading, and error states | Designers, frontend | Copies of the design |
| Acceptance criteria | Observable results with the values to check; Given/When/Then for a flow of steps | QA, planners | "Works", internal steps |
| Affected areas | Screens and features the change touches, so QA knows what to recheck | QA | File paths |
| Environment, Pre-conditions, Steps to reproduce, Expected result, Actual result, Impact | What was observed, as observed: version, the state before the steps, steps anyone can follow, the exact error message and screenshots, how often, who is affected, any workaround, whether it worked before | QA, everyone | Guesses about the cause |
| Tasks, Affected files, Suspected cause, Files to fix | Developer detail; a suspected cause stays marked as a guess | Developers | |
| Notes | Anything else developers should know that fits no other section | Developers | Progress notes |

## Feature (`feature.md`)

```markdown
---
name: Feature
about: Implement a new feature.
title: ""
labels: "feature"
assignees: ""
---

## Overview

<!-- One or two sentences anyone on the team can read: what changes and why. -->

## Background

<!-- Who runs into what, in which situation, and why it matters now. -->

## Requirements

<!-- What users can see and do once this is done, one item per line. -->

- ...

## Design (Optional)

<!-- Links to designs or screenshots, including empty and error states. -->

## Acceptance criteria

<!-- Observable results with the values to check. QA tests against these. -->

- [ ] ...

## Tasks

<!-- Developer tasks, grouped by category. Keep the categories the change touches. -->

### Database

- [ ] ...

### Backend

- [ ] ...

### Frontend

- [ ] ...

### API documentation

- [ ] ...

### Project documentation

- [ ] ...

## Notes (Optional)

<!-- Add anything else worth knowing. -->
```

## Enhancement (`enhancement.md`)

```markdown
---
name: Enhancement
about: Improve an existing feature.
title: ""
labels: "enhancement"
assignees: ""
---

## Overview

<!-- One or two sentences anyone on the team can read: what changes and why. -->

## Current behavior

<!-- What users experience today, and what is wrong with it. -->

## Proposed change

<!-- What users will experience after the change. -->

## Expected outcome

<!-- The benefit, with numbers where possible. -->

- ...

## Design (Optional)

<!-- Links to designs or screenshots of the changed screens. -->

## Acceptance criteria

<!-- Observable results with the values to check. QA tests against these. -->

- [ ] ...

## Affected areas

<!-- Screens and features this touches, so QA knows what to recheck. -->

- ...

## Tasks

<!-- Developer tasks. -->

- [ ] ...

## Affected files (Optional)

<!-- Files the change touches. -->

- ...
```

## Bug Fix (`bug_fix.md`)

```markdown
---
name: Bug Fix
about: Fix a bug.
title: ""
labels: "bug"
assignees: ""
---

## Summary

<!-- One sentence on what goes wrong, where, and for whom; not how to fix it. -->

## Environment

<!-- Version or build, browser, OS or device, and account role. -->

## Pre-conditions (Optional)

<!-- The state needed before the steps: account, data, settings. -->

## Steps to reproduce

<!-- Steps anyone can follow, starting from a known screen. -->

1. ...

## Expected result

<!-- What should happen. -->

## Actual result

<!-- What happens instead, with the exact error message and screenshots or recordings. -->

## Impact

<!-- How often it happens, who is affected, any workaround, and whether it worked before. -->

## Suspected cause (Optional)

<!-- The cause and the fix if known, kept apart from what was observed. -->

## Files to fix (Optional)

<!-- Files that need to change, if known. -->

- ...
```
