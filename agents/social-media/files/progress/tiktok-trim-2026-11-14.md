# TikTok trim + YouTube 1/day, 14 Nov 2026 (Australia/Brisbane)

Trigger: Dan (t48u, 14 Nov 2026): "Reduce tiktok posting to minimum free up slots for more @aimythsexplained content action recommendations". Saved send rule covers Buffer scheduling for YouTube and TikTok. Constraints kept: no shareNow, no deletes, no spend or upgrade, LinkedIn and Interest Inc untouched, promote routine still paused.

## Result (verified with list_posts after edits)
| Channel | Before | After |
|---|---|---|
| TikTok @aimyths.explained | 143 scheduled, ~4/day (carousel + video per topic, 2 topics/day), to 27 Dec | 78 scheduled videos, 1/day, 14 Nov to 30 Jan 2027, 20:00 (17:00 on 21-27 Dec); 65 drafts |
| YouTube you first (@AIMythsExplained) | 79 scheduled, 2/day (12:00 + 19:00) to 19 Dec, 1/day to 27 Dec | 78 scheduled, 1/day 19:00, 14 Nov to 30 Jan 2027; 1 draft (duplicate ai-water-use) |

Same topic on both channels every day (78/78). No duplicates, no gaps.

## How
- edit_post with saveToDraft (text only, which kept the media and title) for 65 TikTok posts: 64 carousels plus the duplicate water video.
- edit_post customScheduled with text, video asset and full YouTube metadata (title, category, privacy, license, notify, embeddable, madeForKids, isAiGenerated) for 42 YouTube posts. TikTok reschedules carried text and video asset only (35 posts).
- Note: Buffer re-validates the whole post on reschedule, so a call with only a new dueAt fails ("requires a video/title/category"). Moving a TikTok post to draft needs only the text.
- All 156 media URLs checked: 206 video/mp4.

## Files
- Change log: backups/tiktok-trim-changes-2026-11-14.csv/.json (id, slug, action, original and new time)
- Snapshots: backups/tiktok-trim-before-2026-11-14.json, backups/tiktok-trim-after-2026-11-14.json
- Backlog: /workspace/shorts/NEXT-AIMYTHS-BACKLOG.md
- Working scripts: /workspace/tiktok-trim/

## Not actioned (needs Dan or out of Buffer)
Long-form video, YouTube Studio retention access, lead-magnet page and email signup, affiliate sign-ups, Instagram Reels channel, playlists and linking Shorts to long-form, and Dan's own voice on long-form. The ad test stays held. Copy on the 20 Interest Inc posts was not reviewed.

## Undo
To restore a carousel: Buffer → TikTok drafts → schedule (original times are in the CSV). To restore 2 a day on YouTube: move the 28 Dec to 30 Jan tail back to its original 12:00 slots, which are also listed in the CSV.
