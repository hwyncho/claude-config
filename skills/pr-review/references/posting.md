# Posting Commands

Post only the draft's `## 리뷰 본문` part, written to a file first; never retype it into the command.

- Body only:

  ```bash
  gh pr review <N> --repo <owner>/<repo> --approve --body-file <file>
  ```

  Use `--comment` or `--request-changes` for the other events.

- With inline comments, send one review with the body and every comment together:

  ```bash
  gh api repos/<owner>/<repo>/pulls/<N>/reviews --input <payload.json>
  ```

  ```json
  {
    "commit_id": "<head SHA>",
    "event": "COMMENT",
    "body": "<the review body>",
    "comments": [
      { "path": "src/app.py", "line": 42, "body": "<comment>" },
      { "path": "src/app.py", "start_line": 40, "line": 42, "body": "<comment>" }
    ]
  }
  ```

  `event` is `APPROVE`, `COMMENT`, or `REQUEST_CHANGES`. `line` is a line of the new file inside the diff; a range adds `start_line`. A GitHub suggestion block in a comment only when it is the complete fix.

- Edit a posted review's body, after the user approves the edit:

  ```bash
  gh api -X PUT repos/<owner>/<repo>/pulls/<N>/reviews/<review-id> -F body=@<file>
  ```

  A review posted with an empty body cannot be edited (422), which is one reason never to post one.
