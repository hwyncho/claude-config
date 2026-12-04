# Review File Layout

The review file is a draft (CLAUDE.md `Draft Files`): everything under `## 게시할 글` is text to post, verbatim, grouped by where it goes; every other section stays local. Drop a section that would be empty. Section names are in Korean because the user reads them as written; the content follows the spec's language.

- Which file: the first full review of a spec goes in `<spec ID>-review.md`, and a partial stage uses the same file with only its sections; a later thread on the spec gets a draft of its own (`<spec ID>-<topic>.md`); a QA verdict gets one per report (`<ticket ID>-verdict.md`, laid out in `qa-verdict.md`). Use the project's names for these files where it has them. Project memory, not this file, keeps the list of verdicts.

```markdown
# <spec ID> 검토 — <topic> (<YYMMDD>)

- 원본: <link>, 최종 편집 <time> (로컬 사본 <same / older: what differs>)
- 내 몫: <the developer-question rows and sections for my role, and the open work it overlaps>

## 요약

| # | 항목 | 짧은 답 | 상태 | 게시할 곳 |
| --- | --- | --- | --- | --- |
| Q1 | <the question as the spec words it> | <one sentence> | 확정 / 제안 / 확인 필요 | <A, B, …> |
| D1 | <a decision from 개발 전에 정할 것 that goes to its owner> | <the recommendation> | 제안 | <C> |

## 현재 형상과 차이

| 요구사항 (§) | 지금 | 구분 | 손댈 곳 | 규모 |
| --- | --- | --- | --- | --- |
| <4.1 page size> | <what the code or environment does now, with where> | 그대로 / 변경 / 신규 / 제거 / 미확인 | <API, data model, migration, job, notification, frontend> | <my part, with a margin> |

- 바뀌면 안 되는 것: <behavior that must stay, and who relies on it>
- 스펙이 깔고 있는 가정: <what the spec assumes about the current system, and where I checked it>

## 개발 전에 정할 것

| # | 정할 것 | 작업에 미치는 영향 | 선택지·비용 | 권장 (가정) | 정할 사람 | 정할 때 |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | <the question> | <what changes in the work> | <options and what each costs> | <recommendation, or the assumption I work on> | <planner, design, another team, me> | 시작 전 / 진행하며 / 범위 밖 |

## 게시할 글

### A. <where: e.g. 8장 확인 표의 "엔지니어" 행>

<text to post, verbatim>

### B. <where: e.g. 5.2 둘째 문장에 단 인라인 댓글, @<owner>>

<text to post, verbatim>

### C. <where: e.g. 확인 결과 블록 (새로 만들 자리)>

<the longer evidence the short answers link to>

## 문서 안 불일치

- <question numbers, terms, the body against the open-questions table, linked documents; one that changes behavior in my area also goes under 게시할 글, in one comment per owner>

## 제외한 차이

- <a design difference left out of the post, and why: e.g. 화면 문구만 다름, 백엔드 영향 없음>

## 확인한 것

- <sources with sections or lines, commands and measurements, what stayed unconfirmed>
```

- Status words: 확정 (code or a measurement backs it), 제안 (the decision is someone else's), 확인 필요 (not yet measured; say what would settle it).
- Gap words: 그대로 (already behaves so), 변경 (behaves otherwise; add "breaking" when existing callers or data break), 신규, 제거 (with what replaces it and how existing data moves), 미확인 (say what would settle it).
- When words: 시작 전 (blocks the start; a dependency on another team stays here unless a written contract exists or I send one that is mine to define), 진행하며 (proceed on the stated assumption), 범위 밖 (not for this spec). Put 시작 전 rows first.
- A technical unknown that is mine to check goes in `개발 전에 정할 것` as a `T` row, with 정할 사람 me and 정할 때 진행하며.
- A decision that overrides a spec sentence also gets a note to frontend and QA under `게시할 글`, naming the sentence, until the spec text changes.
- In table cells and comments for planners and QA, say what users see, in the spec's terms; service names, codes, and functions stay in the evidence block or `## 확인한 것`. Give options by what changes for users, then the work each takes.

## Examples

A short answer in a table cell, with its evidence block linked:

```markdown
| 엔지니어(BE) | 지금은 호출 지표가 수집되지 않아, 24시간 그래프를 그리려면 수집 설정을 먼저 켜야 합니다. ([확인 결과 1](<block link>)) |
```

A first request on one sentence, as an inline comment:

```markdown
@<owner> 5.2 의 "최근 7일" 이 화면을 연 시각부터인지 자정 기준인지에 따라 집계 쿼리가 달라져서 여쭙니다. 어느 쪽인지 정해 주실 수 있을까요? 지금 구현은 화면을 연 시각부터 셉니다.
```
