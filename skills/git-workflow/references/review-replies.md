# Review Replies

How to answer reviews on my own PRs. CLAUDE.md `Draft Files` holds the rules for every reply (open with the substance, keep the counterpart's terms, summary first), and CLAUDE.md `Outbound Drafts and Posting` holds drafting, verification, and approval.

## 🔁 Review Round

1. When a review arrives, read every comment and report a response plan: for each comment, fix, explain, or decline, with the reason; and whether a backport or a PR body update follows. A comment that asks the code to depart from a spec sentence is not a fix until the spec's owner agrees: plan it as a decline that cites the sentence, or as a question to the owner, unless the owner's agreement is already recorded (cite it). Do nothing else yet.
2. The go-ahead covers only the steps it names, for this round only. "대응을 진행해주세요. 커밋, 푸시 후 회신" covers the commits, the push, and the replies of the approved plan: post those replies without showing each draft (CLAUDE.md `Approval`), but stop and show any reply that goes beyond the plan (a new claim, a changed decision).
3. Make one commit per review comment (`Review-Response Commits` in SKILL.md) and verify each.
4. Replies that cite a commit go out after that commit is on the PR.
5. If the PR has a backport PR and the go-ahead covers it, cherry-pick the same commits there and comment on the backport PR with the list of commit title links.
6. Do not edit the PR body during the review. After the reviewer approves, compare the body with the final branch (documentation-consistency pass); if it has drifted, propose the edit as a draft and apply it after approval.
7. Resolve review threads only when asked, and only threads where my fix reply follows the comment and the reviewer approved afterwards.

## 🧱 Reply Layout

Write for a reviewer who skims and for an agent that parses: the point first, then the same labeled parts in the same order every time.

1. **Opening line** — depends on where the reply goes (see Opening Lines). A reply without a fix in an inline thread has none.
2. **Summary** — one or two sentences, after a blank line when there is an opening line and at the very top otherwise: what you did or decided and why, in the reviewer's terms. Write it so that reading only the summary is enough. No `요약:` prefix, and do not just repeat the commit title.
3. **Labeled parts** — a bold label on its own line with its bullets directly below it. Use these labels in this order, and leave out a part that has nothing to say:
   - A reply with a fix: `**원인**` (what was wrong; confirm the reviewer's finding as fact when it holds, e.g. "말씀하신 대로 …") → `**수정**` (what changed, including docs and specs) → `**테스트**` (tests added; say they fail on the code before the fix when you checked that) → `**검증**` (what you ran and the result, with counts).
   - A reply without a fix (explanation, decline, or question): `**근거**` (the facts, and where it was decided: the spec section linked to its exact anchor, the ticket) → `**바뀌는 조건**` (when declining: what would change the answer) or `**확인 요청**` (what you need from the reviewer).

- Keep each part to one to three bullets, one fact per bullet, nested at most two levels. Longer detail goes to the commit message, the PR body, or a linked doc.
- A small fix (a typo, a comment, a rename) can stop after the summary.
- Put code identifiers, file paths, commands, and error codes in backticks. Give links descriptive text rather than bare URLs; the quote block of a top-level reply is the exception.
- Use bold labels, not Markdown headings: `#`–`###` render as large titles inside a comment thread.
- When a long reply makes a proposal backed by measurements, put the proposal before the results and mark the boundary with a line such as "아래는 시험 결과입니다."

## ✉️ Opening Lines

- **Inline thread reply that includes a fix** — start with the commit title linked to the PR commit:

  ```
  [<commit title>](https://github.com/<owner>/<repo>/pull/<PR_NUMBER>/commits/<full-sha>) 으로 수정하였습니다.
  ```

  The title+link form is canonical — do NOT reference the commit as a bare backtick short hash (e.g. `` `573efb3` 로 수정했습니다 ``). A reply without a fix (explanation / respectful pushback) starts directly with the summary.

- **Reply to a top-level PR comment or to a review itself** (no inline thread) — start with a quote block containing the author @mention, the comment/review URL, and the original text (omit the text and keep only mention + anchor link when replying to a whole review or a long comment), then a blank line and the summary:

  ```
  > @<author>
  > https://github.com/.../pull/<PR_NUMBER>#issuecomment-<id>
  > <original text>

  <summary>
  ```

- **Reply to a whole review with several points** — answer each inline comment in its own thread. The reply to the review itself is an index: the quote block, the summary, then one bullet per point under the reviewer's own label with its outcome and link (e.g. `- **[P1] 이름 중복**: [<commit title>](<link>) 으로 수정`).

## 📝 Content

- Answer every request in the comment, on the axis it was asked. If the reviewer asked for a fix and a test, cover each; if you leave one out, say so and why — in a fix reply, as the last bullet of `**수정**`.
- Answer only what the comment raised. Do not add unrelated changes, the status of other PRs, or questions unrelated to the comment.
- Do not promise follow-up work or schedules that have not been agreed; state what would be needed instead.
- If this round changes something an earlier reply said, correct it explicitly in that reply's thread.
- If the fix touches the same function as another open PR, say which one merges first and who rebases.

## 🔤 Terms

- In a review, the words the reader already has are the reviewer's terms for what they pointed out, the PR body's terms, code identifiers (functions, fields, error codes), and the spec's terms. Keep them; do not swap in your own paraphrase or translation.
- When the reviewer and the PR body name the same thing differently, use the reviewer's term and give the other once in parentheses (e.g. `Rename`(이름 바꾸기)).
- Refer to the reviewer's points by their own labels — priority tags such as `[P1]`, numbers, option letters.

## 📮 Posting

- Link the commit by its full SHA on the PR (`/pull/<PR_NUMBER>/commits/<full-sha>`). Before posting, check that the SHA is listed in `gh pr view <PR_NUMBER> --repo <owner>/<repo> --json commits`.
- Reply to an inline review comment inside its thread (`gh api repos/<owner>/<repo>/pulls/<PR_NUMBER>/comments/<comment-id>/replies -F body=@<file>`): one reply per review comment, each linking its own commit.
- Reply to a top-level comment or to a review itself with a new PR comment (`gh pr comment <PR_NUMBER> --repo <owner>/<repo> --body-file <file>`).
- `<file>` holds exactly the text to post, without the draft's `## 확인한 것` section (CLAUDE.md `Right Before Posting`).

## 🔖 Examples

A reply with a fix:

```markdown
[GH-42 [fix] Reject duplicate names when renaming a tag](https://github.com/<owner>/<repo>/pull/57/commits/<full-sha>) 으로 수정하였습니다.

태그 이름을 바꿀 때도 같은 이름의 태그가 이미 있는지 확인하고, 있으면 이름을 바꾸지 않고 `duplicate_tag_name` 오류를 돌려줍니다.

**원인**
- 말씀하신 대로 `renameTag` 가 중복 검사 없이 바로 저장했습니다. 중복 검사는 새 태그를 만드는 `createTag` 에만 있었습니다.

**수정**
- `renameTag` 도 `createTag` 와 같은 `ensureUniqueName` 검사를 거칩니다. 겹치면 태그는 예전 이름 그대로 남습니다.
- `docs/tags.md` 의 이름 변경 절에 이 경우를 적었습니다.

**테스트**
- 같은 이름의 태그가 이미 있을 때 이름 변경이 거부되는 테스트를 더했습니다. 고치기 전 코드에서는 실패합니다.

**검증**
- `make test` 통과(412 passed), `make lint` 통과
```

A reply without a fix (decline):

```markdown
같은 ID 의 파일은 바뀌지 않는다는 것이 저장소 정책이라, 이번에는 고치지 않으려고 합니다.

**근거**
- [저장소 정책의 새 버전 절](<spec URL>#<anchor>): 새 버전은 새 이름으로 저장하고, 이전 버전은 그대로 둡니다.
- 지금 API 에도 저장된 파일을 바꾸는 경로는 없습니다.

**바뀌는 조건**
- 같은 ID 의 파일을 바꿔야 하는 경우가 생기면, 캐시 크기까지 함께 다루는 방법으로 따로 정리해야 할 것 같습니다.
```
