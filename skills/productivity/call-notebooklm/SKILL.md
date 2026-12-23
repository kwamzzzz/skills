---
name: call-notebooklm
description: Extract the full text of a link or large file through NotebookLM (YouTube video, web page, long PDF or document) when it can't be read directly or is too big to read. Uses the user's main Google account via the nlm CLI, and deletes the notebook afterwards unless the user says to keep it.
---

# Call NotebookLM

NotebookLM does the heavy lifting: it reads the source, and you pull its raw text back. Run plain `nlm` (default profile = the user's main account). Confirm the account and the user's permission to send this source to NotebookLM before uploading. If either is unclear, stop and ask.

## Steps

1. **Check the login.** `nlm login --check`. If it fails, stop and ask the user to type `! nlm login --storage protected`.
2. **Make a notebook.** `nlm notebook create "Transcript – <short title> (temp)" --json`, then read `notebook_id`.
3. **Add the source and wait.**
   - Link: `nlm source add <notebook_id> --url "<url>" --wait --wait-timeout 300 --json`
   - File: `nlm source add <notebook_id> --file "<path>" --wait --wait-timeout 600 --json`

   Read `source_id`.
4. **Pull the text.** `nlm source content <source_id> --output <scratchpad>/<name>.txt`. Done when the file exists and its size is plausible for the source (a 40-minute video ≈ 35–40k characters).
5. **Delete the notebook.** `nlm notebook delete <notebook_id> --confirm`, unless the user said to keep it.
6. Read the text file and carry on with the task.

## Know before you use it

- A YouTube transcript from here has **no timestamps**. If you need to know *when* something is said (for example to screenshot that moment), read YouTube's own transcript panel in Chrome first, and use this skill as the fallback.
- If a step fails, quote its first error line and stop. Don't retry a failed add more than once. "Rate limited" means the NotebookLM limit is reached: report it along with the reset time from `nlm usage --json`.
