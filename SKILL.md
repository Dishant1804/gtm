---
name: gtm
description: Plan, build, run and diagnose B2B outbound and go-to-market (GTM) systems. Covers ICP and TAM research, offer design, lead sourcing, Clay qualification and enrichment waterfalls, cold email copy, domains, inboxes, warmup and deliverability, campaign metrics, reply handling, speed to lead, show rate, cold calling, and n8n or AI outbound automation. Use whenever the user wants leads, meetings, pipeline or first customers from outreach, asks to write or review a cold email or sequence, build or score a prospect list, size a market, forecast outbound results, or work out why a campaign gets no replies, even if they never say "GTM" or "outbound". Not for inbound newsletters, transactional email, SEO, or in-app product copy.
license: MIT
---

# GTM engineering

Run outbound as one system: math, research, offer, data, sending, copy, operations, replies. The stages are ordered by leverage. A mediocre email to a precise list beats a precise email to a mediocre list, so resist starting with copy.

## Start every task

1. **Load the company context.** Look for `gtm-context.md` in the project, then for a README, site copy, CRM export or call transcripts. You need: what is sold, deal size, best customers, proof points, current volume, target regions. Derive what you can. Ask one short question only for a gap that would change the answer. If the user will return to this work, offer to save the facts as `gtm-context.md`.
2. **Find the stage** in the table below and read only that reference.
3. **Check the stage upstream.** If asked for copy and there is no defined ICP or offer, state the assumption you are using and deliver the copy anyway. Say what upstream gap limits it.
4. **Deliver the artifact**, not advice about it: the list spec, the prompt, the variants, the forecast, the workflow.

| The user wants | Read |
|---|---|
| Who to target, ICP, TAM, positioning, which offer to lead with | `references/research-and-offer.md` |
| Build, qualify, score, enrich or verify a list; buying signals | `references/data.md` |
| Domains, inboxes, sequencer, warmup, spam problems | `references/infrastructure.md` |
| Write, review or test cold emails, subject lines, follow-ups | `references/messaging.md` |
| Launch settings, read metrics, diagnose or improve a campaign | `references/operations.md` |
| Reply templates, reply agent, calling, show rate, CRM handoff, what to automate | `references/replies-and-revops.md` |
| Any live send or call, or a question about opt-outs, GDPR, CAN-SPAM | `references/compliance.md` |
| Learn GTM engineering, portfolio, career | `references/learning-path.md` |
| A full outbound motion from zero | All except learning-path, in table order, one stage at a time |

## The number that governs everything

**Contact-to-lead** is the count of unique people contacted per interested reply. It measures the whole machine. Reply rate mainly reflects deliverability, and positive reply rate mainly reflects the offer.

| Contacts per lead | Reading |
|---|---|
| Under 50 | Top-band offer |
| About 300 | Strong benchmark |
| Up to 500 | Healthy |
| 500 to 1,000 | Workable. Improve the offer first |
| 1,000 to 5,000 | Weak. Rework offer and targeting |
| Over 5,000 | Broken. Rule out deliverability, then question whether the offer suits cold email |

Enterprise targets run about 3x higher. Contacts are people and emails are sends: with one follow-up, a contact can cost two sends. Keep the two apart, because mixing them doubles or halves a forecast.

Do forecasts with the script instead of in your head:

```bash
python3 scripts/gtm_math.py funnel --contacts 60000 --ratio 500 --deal-size 12000
python3 scripts/gtm_math.py capacity --sends-per-day 2000 --per-inbox 15
python3 scripts/gtm_math.py coverage --tam 40000 --sends-per-day 2000
```

Run paths relative to this skill's folder. `--help` lists every assumption; replace the defaults with the user's real rates whenever they exist.

## When a campaign underperforms

Check in this order, because each layer hides the ones after it: **deliverability, list, offer, copy**. Copy is the usual first guess and is rarely the cause. Ask for the sends, unique contacts, replies, positive replies and bounces before you name a cause. `references/operations.md` has the diagnosis table.

## How to treat the numbers here

The benchmarks come from one outbound agency's practitioner guide. They are that agency's self-reported results, not independent research, and prices and provider limits change.

- Use them as starting assumptions, and label them as benchmarks when you quote them.
- The user's own data wins as soon as there is enough of it.
- Check current prices, limits and model names before the user spends money on them.
- Present a forecast as a range (for example 300, 500 and 1,000 contacts per lead), never as a promise.

## Guardrails

- **Get explicit approval before anything leaves the machine or costs money**: sends, calls, domain or inbox purchases, paid enrichment runs, CRM writes. Show the exact audience, count, copy and cost first. A burned domain or a bad blast cannot be undone.
- **Never invent proof.** Case studies, numbers, guarantees, "I signed up to your newsletter" and "built one for a firm like yours" must be true. Leave a `{{PLACEHOLDER}}` and tell the user what to supply.
- **Never invent data.** Emails, signals and firmographics come from a source or stay blank. Record the source with each.
- **Test on a small sample first**: 50 records before a qualification run, one segment before a full launch.
- **Read `references/compliance.md` before any live launch.** Outbound law varies by country and the guide behind this skill did not cover it.
- Protect prospect data. Do not commit lead lists to a repository or paste them into tools the user has not approved.
