# Jira Tickets

## 📋 Project Conventions

- Read the project's CLAUDE.md and memory first: the key prefix, issue types, required and custom fields, the statuses and their transitions, the estimate scale, where local ticket documents live, and whether a posted or merged PR comes with a transition and a comment. None of these are guessed.
- Without a ticket template in the project, start from `jira-template.md` (Task or Bug). Its metadata lines are for local documents and drafts; in Jira itself those values are fields.
- Estimates (story points or another scale) follow the project's scale and reference tickets in memory. Put a proposed value and a one-line reason, naming the reference ticket it was compared with, in the report; the user or the team sets the value, and setting the field is a post. Until then the draft's line says `미정`. Without a scale, leave the line out. Jira's velocity and burndown charts count only parent-level estimates, so sub-task points do not show there; whether to estimate sub-tasks is the team's call.
- The Jira summary is the title alone; Jira shows the key. A local document's heading is `# [<KEY>] <title>`, or `# <title>` until the ticket exists.

## 🔌 Access

- Use the Jira access this session has: a Jira connector, or the REST API called from a logged-in Jira tab through the browser tool, where same-origin requests carry the session. Without either, or for attachments the access cannot upload, give the user the text to paste, the fields to set, and the files to attach.
- Text to paste goes in as plain text: the editor turns pasted plain-text Markdown, tables included, into rich text. If a table stays as text, the editor's paste options offer "Use Markdown".
- Never put a credential or an API token in a command, a file, or memory.
- Read the ticket back after every write to confirm what was stored.

## 📝 Body Format

- Jira stores rich text as ADF. REST v3 takes ADF; REST v2 takes wiki markup and converts it, which can merge code spans that touch each other.
- For a body or comment with tables, code, or mentions, post ADF through v3 and check the stored ADF afterwards.
- To change a posted body or comment, start from its stored ADF and replace only the nodes the draft changes. Keep media (inline images), mentions, and panels as stored: a Markdown draft cannot carry their IDs, so rebuilding them from Markdown drops the images from the body and turns mentions into plain text. Send it back with v3 and read it back.
- Write the draft file in Markdown for review; convert only when posting.

## 🔁 Status and Comments

- A transition is a post. When the project pairs PR events with transitions, propose the transition and its comment together in the report on the posted or merged PR, and run them only after approval.
- Closing is a transition to the project's done or cancelled status, with the resolution its workflow asks for (e.g. Done, Won't Do, Duplicate); a merge closes nothing unless the project's automation does it.
- A transition without a screen can drop a comment sent with it; post the comment separately and read it back.
- A comment that announces PRs lists the PRs and one line of scope each. Verification results go in the PR body; on the ticket, tick the acceptance criteria and add any limit found to its risks. When a later PR joins the same ticket, edit the earlier announcement instead of adding another.

## 🔗 Links

- Link types have a direction. After creating a link, read the ticket back and check which side shows which phrase; for `Blocks`, the `inwardIssue` is shown as the one that blocks.
- Parent and child relations follow the project's hierarchy (epic, story, task, sub-task); create no parent ticket unless asked.
