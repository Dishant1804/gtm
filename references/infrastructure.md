# Sending infrastructure

Contents: domains, capacity, inboxes, sequencer, warmup, monitoring, burned accounts.

Prices and limits below are from the source guide. Check current values before a purchase.

## Domains

- Never send cold email from the main domain. If sending burns, company email burns too.
- 3 mailboxes per domain.
- Prefer `.com`. `.xyz` and `.info` are cheaper at volume.
- Use variations of the brand name, with no numbers or hyphens. Never imitate another company's domain.
- Redirect each domain to the real site, so recipients can see who is writing.
- Set SPF, DKIM and DMARC on every domain.
- Spread bulk purchases across registrars (Porkbun, GoDaddy, Name.com).

## Capacity

Google's safe range is 10-20 cold sends per inbox per day, and 15 is the sweet spot. Plan at 15 and treat 20 as the ceiling.

| Sends per day | Inboxes at 15 | Domains | Inboxes at 20 | Domains |
|---|---|---|---|---|
| 1,000 | 67 | 23 | 50 | 17 |
| 2,000 | 134 | 45 | 100 | 34 |
| 10,000 | 667 | 223 | 500 | 167 |

Add reserve inboxes warming in the background: 1:1 is ideal and 20% is the minimum. Without a reserve, a burn means about two weeks dark. Use `gtm_math.py capacity` for inboxes, domains, reserve and cost.

A quoted budget often covers live inboxes only. Include reserve inboxes, the sequencer, domain registration, data and verification.

## Inboxes

- Resellers such as ScaledMail cost about $3 per inbox against about $8 direct, and they set up DNS.
- Google is the most consistent default. If you diversify, go 50/50 Google and Microsoft.
- For enterprise targets, go up to 70% Microsoft, because matched-provider placement is better.
- Microsoft Azure is a different build: 2-3 sends per inbox, 49 inboxes per domain.
- Skip generic SMTP inboxes.
- Companies over 10,000 employees sit behind gateway security. Expect about 3x the contacts per lead.

## Sequencer

| Volume per month | Tool | Approximate cost |
|---|---|---|
| Over 50,000 | EmailBison (isolated IP, strong API, priced by inbox) | From $500 |
| Under 50,000 | Smartlead or Instantly | $90 |

## Warmup and ramp

| Phase | Protocol |
|---|---|
| Warmup day 1 | 5 warm emails per inbox |
| Days 2-15 | Add 1 per day, up to 20. Fifteen days minimum |
| Settings | 70%+ open and reply engagement, same window as live sending |
| Cold ramp | Start at 5 per day, add 1 per day, up to 15 |
| Reply rate drops after an increase | Step back and hold |

From purchase to full volume at 15 per inbox takes about 25 days. Say this early, because users often expect to launch this week.

## Monitoring

| Check | Cadence | Tool |
|---|---|---|
| Inbox placement | Weekly, monthly at minimum | EmailGuard |
| Bounce rate per account | Weekly | Sequencer |
| Reply rate trend per account | Weekly | Sequencer |
| Spam complaint rate | Weekly | Google Postmaster Tools, keep under 0.3% |
| Replies across inboxes | Daily | MasterInbox |

## Burned accounts

| Symptom | Action |
|---|---|
| Placement decays | Remove the account, swap in a reserve |
| Bounces climb on one account | Pull it before it drags the domain down |
| Replies collapse across one domain | Retire the domain, keep the rest sending |

Do not try to revive an account. But find the cause first: if the list or complaint rate caused the burn, replacements will burn too.
