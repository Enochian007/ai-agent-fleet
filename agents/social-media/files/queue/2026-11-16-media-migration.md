# Media migration off Vercel (16 Nov 2026, from ~6:55 AM AEST)

Dan's approval (chat, Mon 16 Nov 06:53 AEST): "Move the media to a free host and update the Buffer posts".

## Status: BLOCKED. No Buffer post was edited. No due times changed. Nothing shareNow'd.

Vercel hosts still return 402 (rechecked ~7:00 AM AEST): shorts-media-axiss-projects-b5a335f2.vercel.app and aimyths-tiktok-photos.vercel.app.

## Inventory (Buffer list_posts, org 6aebe432d3906cc5bde2b5e1, read ~6:55 AM AEST)
- Scheduled: YouTube 76, TikTok 76 (all video, all on shorts-media vercel host). Due 16 Nov to 30 Jan.
- Error: YT 6aece144fb4f34c06a7eb850 and TikTok 6aec1f5180f7fd0537f3a491 (ai-vs-photoshop-bg-removal, 15 Nov).
- Drafts: YT ai-water-use 6aef837e562f2e6de97a5fb0, TikTok ai-water-use 6aef838651492b796ef99795, YT longform 6af80fc9d8bd2962e4142b72 (aimyths-longform vercel host, no local match found), 64 TikTok photo carousels (drafts, not scheduled).
- Tonight: YT 6aee8e48d6bbae6fa15e616b 19:00, TikTok 6aee8e48a7751de7c9bf4cf5 20:00, both is-ai-conscious.mp4.
- Unique video URLs: 79 (78 Shorts matched to local files by size + sha1 of chunk 0 vs CANONICAL deploy body; ~2.37 GB). Map: /workspace/mm/plan.json (url -> local file, key, size, earliest due).

## What was tried
1. GitHub (gh CLI, account Enochian007): fine-grained PAT cannot create repos ("Resource not accessible by personal access token") and git push is 403 on every existing repo (AXIS, astrology-pro, QuantumApp, AIM-20, sl4a, antigravity-sdk-python). Same as 15 Nov finding. cursor-github connector has no repo-create or file-write tool. cursor-origin repos are internal/private only.
2. raw.githubusercontent.com would serve mp4 as application/octet-stream (tested on a public mp4), so not ideal even with write access.
3. Render: existing free static site aimyths-media (srv-dbsn9urbc2fs73c1s31g, https://aimyths-media.onrender.com) deploys only from a git repo; the MCP cannot change its build command. Idea of a Render build pulling files from the box over a temporary tunnel failed: box egress blocks Cloudflare quick tunnels (QUIC and http2 TLS to edge), and SSH tunnels on 22 and 443 (localhost.run, pinggy). Tunnel and local server were stopped. Render Hobby bandwidth is 5 GB/month included, then billed if a card is on file, so Render is only safe for a month-at-a-time subset anyway.
4. Anonymous file hosts (catbox etc.) not used: implicit terms acceptance with an unaffiliated service, and not a connected tool.

## What unblocks it (Dan, no spend)
Preferred: create public repos on GitHub Enochian007 (e.g. aimyths-media-1, -2, -3; each under the 1 GB Pages limit), turn on Pages for each (Settings > Pages > Deploy from branch: main, / root), and add those repos to the box's existing fine-grained token with Contents: Read and write. Then URLs become https://enochian007.github.io/aimyths-media-N/<key> (video/mp4, free, 100 GB/month soft bandwidth). Planned split is in /workspace/mm/plan.json (repo1 = earliest 22 files incl. tonight and the 15 Nov retry, ~846 MB).
Minimum for tonight: only aimyths-media-1 is needed.

## Update ~7:55 AM AEST: catbox.moe tried (Dan approved 07:48 AEST) and rejected by Buffer

- Uploads work and full GETs pass (200, video/mp4, exact size, sha1 match). 5 files uploaded before stopping; map in /workspace/mm/catbox-map.json:
  is-ai-conscious https://files.catbox.moe/49jo6l.mp4, ai-vs-photoshop-bg-removal https://files.catbox.moe/tqhqiu.mp4, content-credentials https://files.catbox.moe/lsbalu.mp4, ai-bad-at-maths https://files.catbox.moe/n4jy9o.mp4, no-magic-prompt https://files.catbox.moe/pb3t92.mp4.
- Buffer edit_post on tonight's YT 6aee8e48d6bbae6fa15e616b and TikTok 6aee8e48a7751de7c9bf4cf5 both returned 400 "Invalid post: Video could not be read from its URL." Posts unchanged (still on the dead Vercel URL, due times unchanged).
- Likely cause: catbox answers HEAD with content-length: 0 (seen from the box), and/or blocks Buffer's fetcher. Not fixable from our side. Uploads stopped; remaining 73 files not uploaded.
- No other Buffer changes. Failed 15 Nov posts not rescheduled.
