# YouTube upload: the "still checking" dialog, and why a new thumbnail looks missing at first

Seen on 2026-12-12 uploading the 100 prisoners video to umath (`XEu--R7hrDo`) through Studio in Playwright, then
setting the thumbnail with `timestamp_generation_agentic/scripts/yt_publish.py --channel umath set-thumbnail`.

**Save on an Unlisted upload opens "We're still checking your content"** (copyright and policy checks run after SD
processing). Its buttons: "Publish anyway" makes the video Unlisted as soon as the SD version is processed (a
"Video processing" dialog then says so and can be closed); "Got it" leaves it Private. For our own animation and
voice, "Publish anyway" on an Unlisted video is the step that finishes the upload. The API read-back right after
showed `privacy: unlisted, upload: uploaded, processing: processing`; about 7 minutes later `processed, succeeded`.

**A freshly set custom thumbnail is not on the CDN yet.** Right after `set-thumbnail` (the API answered OK and
`snippet.thumbnails.maxres.url` was `.../maxresdefault.jpg`), both
`https://i.ytimg.com/vi/<id>/maxresdefault.jpg` and `.../hqdefault.jpg` returned YouTube's 120x90 placeholder, even
with a cache-busting query. Studio's edit page (`https://studio.youtube.com/video/<id>/edit`) showed the new
thumbnail at once. So: verify a thumbnail in Studio (screenshot), not by downloading the i.ytimg image, and expect
the watch page to lag for a few minutes.

**Title through the API from a file, not an argument.** `yt_publish.py set-title` takes the first non-empty line of
a UTF-8 file (Armenian as a command argument from Git Bash to Windows Python gets mangled), so the title line of
`animations/youtube/<key>.txt` is the source for both the title and, after its `---`, the description.
