# QA Verdict

How to judge whether a reported behavior is a bug by the spec. Work through the steps in order; the first one often settles it before the spec is read.

1. **What was run.** The build and the versions of the components involved, the version that carries any fix, and the environment settings the expected result depends on. A build without the fix or a different setting is an environment verdict; check this before reading the spec.
2. **The spec.** Read it literally (SKILL.md `Read Literally`), with the owner's later decisions in its threads, cited by date and author.
3. **One verdict.**
   - **Bug**: the spec says X and the behavior is not X. Name whose part must change: mine or another team's. Name another component only after reproducing it; until then it is a hypothesis.
   - **As specified**: name the sentence or the owner's decision. Say why the reporter saw what they saw and how to see the expected behavior.
   - **Undefined**: the spec does not decide it. Name the design decision or convention that produced the behavior, and give the options in the `Decide Before Building` format.
   - **Environment**: what differed, and what to recheck on.
4. **The criterion.** Use the spec's own wording in the verdict and in any recheck note, not a paraphrase that happens to give the same result in one environment. A recheck note names the version of the component that carries the fix and any environment setting the criterion depends on.
5. **The draft.** One draft per report, `<workspace>/.claude-drafts/<ticket ID>-verdict.md` (CLAUDE.md `Draft Files`) unless the project names it otherwise: the verdict in one line, the quoted passage, the text to post, and the evidence in `## 확인한 것`.
6. **The record.** After posting, add the verdict to project memory with the clause or decision it cites. When that clause or decision changes, list the affected verdicts for the user, saying whether the behavior or only the reason changes.

Verdict words in Korean drafts: 버그 / 스펙대로 / 미정의 / 환경.
