# GitHub Issues

## 📋 Templates and Style

- Read the issue section of CONTRIBUTING.md and `.github/ISSUE_TEMPLATE/` first. Use a template's section names, language, and labels as they are. Pick the template by the label the issue already has, or by the kind of work (a new feature, a change to an existing one, a bug).
- Without `.github/ISSUE_TEMPLATE/`, take a default template from `github-templates.md`. When the repository has templates and none fits, ask which to use; a blank issue is an option only if `config.yml` does not set `blank_issues_enabled: false`.
- An issue form (a `.yml` template) is not used by `gh issue create`, so write the body the way GitHub renders a filled form: each field's `label` as a `###` heading in the form's order, the answer under it, and `_No response_` under an optional field left empty. Fill every `required` field; nothing checks a body file.
- Follow what the template and CONTRIBUTING.md say about filing, not only their sections. Some repositories accept only issues written by a person: there, say so and leave the writing to the user instead of drafting the post.
- A template whose front matter lists labels: pass them with `--label` when creating from a body file, and only labels the repository has (`gh label list --repo <owner>/<repo>`).
- For tone and length, read recent closed issues: `gh issue list --repo <owner>/<repo> --state closed --limit 3 --json number,title,body`.
- A file list the template asks for (e.g. affected files) names every file the change touches.

## ⌨️ Commands

Read the repository from the checkout, never hard-code it: `gh repo view --json nameWithOwner --jq .nameWithOwner`. Pass `--repo <owner>/<repo>` to every command, and pass bodies as files. The draft's header block gives `--title`, `--label`, and any other flags; the body file holds only the body below it.

```bash
gh issue view <N> --repo <owner>/<repo> --json title,body,labels,state
gh issue create --repo <owner>/<repo> --title "<title>" --label <label> --body-file <file>
gh issue edit <N> --repo <owner>/<repo> --title "<title>" --body-file <file>
gh issue comment <N> --repo <owner>/<repo> --body-file <file>
gh issue close <N> --repo <owner>/<repo> --reason "not planned"
```

- `gh issue close` takes a comment only as a string; post a longer closing comment with `gh issue comment --body-file` first, then close with `--reason completed` or `"not planned"`, or with `--duplicate-of <M>` for a duplicate.
- Screenshots and recordings the user gives go up with `--attach <path>` on `create`, `edit`, or `comment` (`gh` 2.99.0 and later; check `--help`). A `![alt](./file.png)` reference in the body file becomes the uploaded file's URL. Look at each file before attaching it: uploading is part of the post.
- Before editing, fetch the current body and edit on top of it, so changes made by others are not overwritten.

## 🔗 Links

- Refer to related issues as `#N`, in the template's section for them or in a `Related issues` section at the end of the body; GitHub shows the back-reference on the other issue.
- When splitting an issue, comment on the original with the new issues.
- One issue across several PRs: only the last PR closes it (`Closes #N` in its body). Earlier PRs mention `#N` with the part they cover, so the issue stays open until the work is done.
- `Closes #N` closes the issue only when the PR merges into the default branch. After a PR into another branch merges, close the issue by hand with a comment naming the PR.
- Use sub-issues (`--parent`), milestones, and issue types (`--type`) only where the repository already does.
