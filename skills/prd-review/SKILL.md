---
name: prd-review
description: Review a PRD or other product spec as a developer — read it literally, check it for what building it needs, compare it with the current system to list what must change or be built, list what must be decided first, answer the questions it puts to developers, check it against designs and linked documents, judge whether a reported behavior is a bug by the spec, and draft the replies, posting only when told to. Use when the user asks to review or check a PRD or spec, compare it with the current implementation, list what must be built or decided before development, answer its developer questions, compare it with a design, find what changed in a revision, or decide whether a QA report's expected result is what the spec says (e.g. "PRD 검토해줘", "현재 구현과 비교해서 뭘 개발해야 하는지 정리해줘", "개발 전에 PRD 에서 정해야 할 것 뽑아줘", "PRD 의 개발자 확인 항목에 답해줘", "Figma 와 PRD 대조해줘", "PRD 가 바뀌었는데 뭐가 달라졌는지 봐줘", "QA 기대 결과가 PRD 와 맞는지 확인해줘"). For turning a spec into tickets or rewriting tickets to a new spec, use issue-ticket; for holding the user's own change to the spec, use self-review.
argument-hint: "[spec ID, URL, or path]"
---

# PRD Review

How to read a PRD or any product spec as a developer and draft what goes back to its authors. Turning a spec into tickets, or rewriting tickets to a new spec, belongs to `issue-ticket`; holding my own change to the spec belongs to `self-review`. CLAUDE.md `Outbound Drafts and Posting` covers every post (draft files, verification, approval, the final re-read), including citing the latest version and looking for the answer before asking; this skill adds what is specific to specs. Loading it authorizes no post.

## ⚖️ Precedence

- The project's rules come first for what they cover: its spec template (which chapter holds the developer questions and where answers go), where specs and their local copies live, who owns which spec or section, and how comments are posted, in its CLAUDE.md or memory.
- A project exception in its CLAUDE.md or memory wins over this skill for that project.

## 🚦 Stages

| The user says | Do | Stop at |
| --- | --- | --- |
| "PRD 검토해줘", "개발 전에 PRD 봐줘" | Prepare, Read Literally, Focus Areas, Gap with the Current System, Decide Before Building, Compare with a Design (when the spec links one), Answer and Ask | The review file: the gaps, the decisions to request, and the answers |
| "PRD 의 개발자 확인 항목에 답해줘" | Prepare, Read Literally, Answer and Ask | The answers and the requests to send |
| "현재 구현과 비교해서 뭘 개발해야 하는지 정리해줘" | Prepare, Gap with the Current System | The gap list |
| "개발 전에 PRD 에서 정해야 할 것 뽑아줘" | Prepare, Read Literally, Focus Areas, Decide Before Building | The decisions to request |
| "Figma 와 PRD 대조해줘" | Prepare, Compare with a Design | The differences that touch my area, and the rest set aside |
| "PRD 가 바뀌었는데 뭐가 달라졌는지 봐줘" | Prepare (what changed) | The changes and what each one affects in my work |
| "QA 기대 결과가 PRD 와 맞는지 확인해줘" | Judge a Reported Behavior, with Prepare after its first step | The verdict with the quoted passage |
| "게시해줘" | Posting | Where each piece went |

- Writing in the spec's answer table, adding or editing its blocks, commenting, and mentioning someone are each a post that needs its own approval (CLAUDE.md `Approval`).

## 🧭 Prepare

1. **The latest version.** Compare the source's last-edited time with any local copy, and read the source when they differ (CLAUDE.md `Verify Before Showing`). The spec includes its comment threads, the meeting notes on its page, and the linked design; a later decision by the owner there overrides the text. If the spec changed since I last read it, read what changed first, and map each change that touches my role to the tickets, commits, and earlier replies it affects; do this again before starting a ticket that depends on the spec.
2. **My share.** The rows of the developer-question table that name my role (where there is none, the questions sent to me in threads, tickets, and chat), the sections my component serves, and where the spec overlaps open work, mine and other teams' open PRs. Check scope claims ("only X", "not needed") against that work before writing them; a neighbour's guide or answer is a claim until code or an environment shows it.
3. **The neighbours.** The designs it links, linked engineering and design documents, the policies it cites, and the current behavior: code, API specs, and a running environment read-only.

## 📖 Read Literally

- Quote each passage I rely on with three to five lines around it, and fix what every subject, example, and parenthesis refers to before concluding (a group or a row, one defined item or the whole list).
- A list of sort keys or conditions runs in priority order unless the spec says otherwise, as in SQL `ORDER BY`.
- Call a sentence ambiguous last, only when two readings still hold after reading it literally. Then ask for a decision and say which reading the current behavior follows.
- Describe someone else's reading by the sentence and how they read it, never as a misreading.
- The current implementation, an earlier ticket, a review agreement, and my own earlier replies are not the spec. A sentence decides only the behavior it names ("not shown" does not decide "ignored when typed"), and a decision covers only the case it answered.
- Collect inconsistencies inside the document as a list of their own: question numbers that do not match, a term used two ways, the body against its open-questions table, and differences from the documents it links. Send the ones that change behavior in my area to the owner before QA finds them, one comment per owner; only cosmetic ones stay in the file. A mismatch between the build and a clear sentence is a change in the gap list; an unclear sentence, or a departure made on purpose, goes to the owner. A requirement a revision dropped without a note is a question, not a removal.

## 🎯 Focus Areas

Read the sections my component serves against these, costliest to miss first. Note an area the spec leaves open only where its answer changes what I build or how it is tested.

1. **Who and what.** Who may do each action, on whose data, and how that maps to the roles the system has today: the context each permission is judged in (tenant, the project a request comes from, the target's project) and what happens when it is missing, and how every role, named or not, passes each authorization layer. The entities involved, how each is identified, and its states.
2. **Every state.** Empty, loading, partial, failed, and unknown values (null, zero, and absent are different), and what is shown for each; retries and concurrent changes.
3. **Limits.** Sizes, counts, page sizes, time windows with their boundaries (time zone, start, inclusive or not, which side computes them), rates, retention, inputs whose unit changes with another option, and what happens past each one and just either side of it. Check each limit on the real read path; where it depends on configuration, ask what users see where it is shorter.
4. **Data.** Where each value comes from, which entities it counts, and how fresh it is; what happens to existing data and to objects earlier releases created (migration, backfill, deletion, upgrade); what must never be logged or shown.
5. **The existing system.** Callers of what it changes, behavior that must stay, other teams' services it relies on and whether they do that today, components on the path that could break a promise (a gateway that logs, a cache), behavior until a dependency lands, rollout and rollback.
6. **Non-functional.** Volume and performance targets, security and privacy, audit, and the metric or event that shows the feature works, each as a number or a checkable condition.
7. **Done.** Whether each requirement can be checked from what is delivered, what the spec puts out of scope, and what it deliberately leaves to the implementer.

## 🧱 Gap with the Current System

- Walk the main use case step by step through the current system before classifying anything.
- For each requirement in my share, check the current behavior (code, API spec, a running environment read-only), note where it lives (file, function), and classify it: **as is**, **change** (name what stops working), **new**, **remove** (what replaces it and how existing users and data move), or **unknown** (what would settle it).
- For each change, new, or remove: what it touches (API, data model and migration, jobs, notifications, frontend), the callers and teams it affects, and a size with a margin for my own part only. Mark a change that breaks existing callers or data as **breaking**.
- For each screen, list what it needs from the API (fields, filters, sort, choice lists), design elements the spec never mentions included, and agree it with frontend before either side builds; look for stubs built on assumptions.
- List apart the behavior that must not change, and what the spec assumes about the current system with where I checked it.
- Stop at the list: it is the input for tickets and design, not the tickets or the design.

## 🚧 Decide Before Building

- Beyond the questions the spec puts to developers, collect what must be decided before building: sentences still ambiguous after Read Literally, areas Focus Areas found open, gaps marked unknown (when there is a gap list), and premises the build needs that the spec never mentions (an identifier, who owns a value, a permission check the system cannot make today).
- When the spec or a meeting names a means, write down the need it serves and ask the owning team whether the platform, with its planned changes, already meets it.
- A word with no checkable value (fast, enough, appropriate, usually, may, etc., and/or, as far as possible) leaves the requirement open until it has a number or a rule.
- Ask only what code, documents, or a measurement cannot answer, and only where the answer changes what I build, how it is tested, or how the work splits. Settle the rest myself and write it down as a working assumption the owner can reject; an assumption nobody saw is one nobody could reject.
- Each item: the question, what it changes in the work, the options with their cost, my recommendation (or best estimate), and who decides (planner, design, another team, or me). Then when it must be settled: **before starting**, **while building** on the stated assumption, or **out of scope** for this spec. A dependency on another team is before starting unless a written contract exists to build against (an API spec, a schema, an agreed document) or the contract is mine to define and I send it first; then it is while building. Either way, confirm it by code or an environment before merging, not by an answer.
- Write each decision as the concrete cases it covers. Where the body, the meeting notes, the design, and the engineering design disagree, record which one I build to, and tell frontend and QA which sentence a decision overrides until the spec text changes.
- A technical unknown that is mine to investigate stays in the review file as **to check**; it is not a question for the planner.
- Before calling the review done, read the spec as a developer who cannot ask its author: a decision they would still have to invent goes on the list.
- While building, when the code cannot follow a sentence, raise it in the spec's thread with options before merging.

## 💬 Answer and Ask

- Answer what each question asks, in one or two sentences, and give it a status: **confirmed** (code or a measurement backs it), **proposal** (the decision is someone else's), or **to check** (not yet measured, with what would settle it). Before marking it, measure it if the user can give access (a login, a VPN, a read-only script they run).
- Cite a policy by its clause and quote its wording; "by policy" alone is not a source. Check that no proposal runs against the policy it cites.
- Schedules, versions, and release scope are not mine to propose. Lay out the decisions needed and the work each option takes (API, frontend), and leave the choice to the planner. Do not state another team's effort; give my own estimate with a margin.
- Take the person who decides from the project's owner map by feature, not the document's author field or the ticket's assignee, and check for a handover. If a counterpart's expectation points to a decision I cannot find, ask the user whether it was settled verbally before drafting a question.
- A first request in a thread opens with one sentence on what I saw and why I ask, then the request.

## 🎨 Compare with a Design

- List every difference in the review file, citing both sides (the design's frame or node, the spec's section).
- List design elements the spec never mentions as a class of their own (each is likely an API field); a behavior conflict between the two is a before-starting decision, never a silent pick.
- Post only the differences that touch my area (for a backend developer: the API contract, the data, notifications); the rest go to the file's set-aside section with a line on why.

## ⚖️ Judge a Reported Behavior

- Follow `references/qa-verdict.md`: first what the reporter ran, then the spec read literally, then one verdict (bug with whose part must change, as specified, undefined, or environment), written in a draft of its own per report.

## 📝 Review File

- Write the first full review of a spec to `<workspace>/.claude-drafts/<spec ID>-review.md` (CLAUDE.md `Draft Files`) in the layout of `references/review-file.md`: a summary table, the gaps, the decisions to make, the text to post grouped by where it goes, the inconsistencies, the set-aside differences, and the evidence. `references/review-file.md` says where partial stages, later threads, and QA verdicts go.
- A table cell or a comment holds the conclusion in one or two sentences. Longer evidence goes into a separate block or section, where the project's template keeps developer findings, and the short answer links to it.
- A request about one sentence goes as an inline comment on that sentence and mentions the person who must answer (the owner of that part), never me; several requests for one owner go in one comment on the first sentence, quoting the others.

## 📮 Posting

- Re-read the spec right before posting (CLAUDE.md `Right Before Posting`): the section may have moved or been answered since.
- Post through the access this session has (a connector, or the page in a browser). Without either, give the user each piece of text with where it goes.
- After posting, record in project memory, per spec: the open questions with their current answers, the inconsistencies still open, and what I promised in a thread, checked against the build before release.
- Threads where I mentioned someone and no answer came: list them for the user when the spec comes up again, rather than pinging on my own.
