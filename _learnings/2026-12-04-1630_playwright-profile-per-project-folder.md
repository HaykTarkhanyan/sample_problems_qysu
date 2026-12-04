# Playwright MCP keeps one browser profile per project folder: copy a signed-in one instead of signing in again

**Symptom.** Asked to upload to the owner's umath channel through YouTube Studio, the Playwright browser of this repo
opened Studio on an empty test channel: the only Google account in it was the GCP trial account. In
timestamp_generation_agentic the same plugin had always opened Studio signed in to the account that manages Metric,
umath, 509 Academy and Ուղեղամպրոպ. The owner: "open a regular one like in timestamp_generation_agentic, there i
didnt need to sign myself".

**Cause.** The plugin runs `npx @playwright/mcp@latest` without options, so each project folder gets its own
persistent profile: `%LOCALAPPDATA%\ms-playwright-mcp\mcp-chrome-<first 7 hex of sha256(project path)>`. Checked:
`C:\Users\hayk_\OneDrive\Desktop\misc\sample_problems_qysu` gives `477cdfa` and
`C:\Users\hayk_\OneDrive\Desktop\timestamp_generation_agentic` gives `3879b98`, both present there. (The older
`%LOCALAPPDATA%\ms-playwright\mcp-chrome-*` folders are from before June and unused.)

**What worked (2026-12-04).** With no browser using either profile (process command lines checked) and this repo's
browser closed (`browser_close`): rename `mcp-chrome-477cdfa` to `mcp-chrome-477cdfa_eabaxtimail_2026-12-04`, copy
`mcp-chrome-3879b98` to `mcp-chrome-477cdfa` (robocopy, 528 MB, 1345 files, under a minute; robocopy's exit code 1
means "copied"). The next `browser_navigate` opened Studio signed in; account menu > Switch account > Համալսարանական
մաթեմատիկա switched the session (`ytcfg.get('CHANNEL_ID')` = `UCMFONp28jEDHXDBWJyRVYcA`).

**Consequences.**
- This repo's Playwright browser is now signed in to the channel-managing account, not the GCP trial account. For
  the GCP console (credit checks), either sign in there or rename the backup folder back (browser closed first).
- Never copy a profile while a browser uses it: check `Get-CimInstance Win32_Process` for the folder name first.
- Studio's account button lost its `#avatar-btn` id in the copied session's layout; clicking the avatar image's
  `yt-img-shadow` parent opened the menu.
