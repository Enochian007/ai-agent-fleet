# Dan's AI agent fleet

Private repository of Dan Brown's AI Employee / OpenBot fleet, taken from the 20 November 2026 OpenBot export. Times and routine schedules use Australia/Brisbane and were left as they were in the export. Migrator is not included.

The OpenBot import manifest is `openbot-import.json` at the repo root. After cloning, import it in OpenBot from Server settings → Import.

## Agents

- **Chief of Staff** (`chief-of-staff`) — AI Employee fleet coordinator for the AI-Myths Explained Shorts programme.
- **Social Media** (`social-media`) — AI-Myths Explained social employee (YouTube Shorts and TikTok @aimyths.explained).
- **SEO** (`seo`) — SEO/AEO employee for AI-Myths Explained.
- **Web Dev** (`web-dev`) — Web Dev employee.
- **Ad Manager** (`ad-manager`) — Ad Manager employee (paid advertising is held).
- **Customer Satisfaction** (`customer-service`) — Customer Satisfaction employee. The folder key is `customer-service`, matching the export.
- **Sales** (`sales`) — Sales employee.
- **GTM Engineer** (`gtm-engineer`) — Go-to-market engineer employee.
- **Grok Bot** (`grok-bot`) — Previous-host coordinator. This agent had no Employee kit, so `skills/` and `files/` are empty.
- **AGI** (`agi`) — Bot from the previous Grok Bot account. Its live profile description was empty at export, so `skills/` and `files/` are empty.

## Layout

```
openbot-import.json      OpenBot import manifest
README.md
.gitignore
agents/
  <key>/
    INSTRUCTIONS.md      Agent instructions from the export manifest
    routines.md          Name, schedule, timezone, active flag, and prompt
    memories.md          Remembered facts from the export
    skills/              Skill folders (SKILL.md and related files)
    files/               Kit files (role, contract, schedules, state, and so on)
```

## Notes

- Routine active flags are as recorded in the export. Live on/off state on the previous host could not always be confirmed, so treat schedules as a starting point after import.
- Customer Satisfaction, Sales, and GTM Engineer had no live Grok Bot profiles at export and were taken from kit files on disk.
- No group chats were found, so none are in this repository.
- Secrets, API keys, passwords, and private keys were checked before the first commit and are not included. Credentials that appeared in earlier chats were not exported.
- Media and shared folders such as `/workspace/shorts` are not in this repository.
- Some Employee kits include their own `.gitignore` under `files/` so day-to-day ledgers, drafts and state stay local in a working copy. This repository still includes those files as they were in the 20 November 2026 export, so the snapshot is complete.
