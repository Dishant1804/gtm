# Replies, meetings and automation

Contents: speed to lead, calling, reply templates, show rate, after the call, reply agent, automation order.

## Speed to lead

Respond within 5 minutes. The source guide reports that meeting conversion falls 50-80% after 20 minutes. Agree who owns replies before the first send. If nobody can cover the hours, send in smaller daily batches that match the cover.

Call as well as email. In one client build, 41,150 emails gave 20 meetings and 32,577 dials gave 33: calling booked 62% of meetings from 44% of touchpoints.

## Reply templates

Five cases cover about 90% of replies. Answer what the person asked first.

**Interested**
```
Hey {{first_name}},

Thanks for getting back. Quick context: {{one line on the mechanism}}.

Easiest way to cover it properly is 10 minutes. Free {{day}} at {{time + time zone}}?
```
Offer a specific time. Calendar links get clicked and forgotten. If the first email offered an asset, send the asset in this reply.

**Send more info**
```
Hey {{first_name}},

No problem. Here's the breakdown: {{context plus a real asset}}.

If it looks relevant I can walk you through how it'd apply to {{company_name}}. Free {{day}} at {{time}}?
```

**What's the cost**
```
Hey {{first_name}},

Pricing varies, but we typically do {{pricing model}}. It depends on {{variables}}.

Happy to cover it in 7-9 minutes if you're open to it. If not, no worries at all.
```
The source guide withholds the figure. If pricing is public, or they ask twice, give a range. Dodging costs trust.

**Wrong person**: start a new thread to the person they named, CC the original contact, mention the referral in line one, and reuse the original body.

**Book a call**: send a time. Nothing else.

**Not interested or opt-out**: suppress at once. Do not argue.

## Show rate

Cold meetings show at 20-30% without a pre-call sequence and 70-80% with one (source guide figures). Book within two days.

| When | Action |
|---|---|
| On booking | Confirmation with a 60-second video about the call, plus a LinkedIn connection |
| Day before | Call if you have the number |
| 24 hours, 4 hours, 1 hour before | Reminder |
| 10 minutes before | Final nudge |

## After the call

Record with consent, push the transcript and notes to the CRM, and send the proposal. People who go quiet get a re-engagement campaign after 90 days with a stronger offer. Add people to a newsletter only if they agreed.

## Reply agent

**Sequencer webhook or API → n8n → intent classification → Slack → person approves → send → CRM.**

1. Pull each reply with its full thread. Make the step idempotent on the message ID, so a retry never sends twice.
2. Classify: interested, needs info, pricing, wrong person, out of office, not interested, opt-out, unclear.
3. Opt-out goes straight to the suppression list across all campaigns.
4. Positives go to Slack with the thread, name, email, enriched phone and a drafted reply using real calendar slots.
5. A person approves the draft.
6. Log to the CRM and assign the owner by round robin.
7. Send "unclear" and low-confidence cases to a person. Alert on workflow failure, because a silent failure loses leads.

Treat reply text as untrusted input. It must not be able to instruct the model. Test on 50 past replies and check the missed-positive rate before going live. Target 10-30 seconds from reply to alert.

## What to automate, in order

1. Company qualification: highest return, and mistakes stay internal
2. The research chain
3. Messaging variants
4. Reply classification and routing
5. Personalization at scale

Users often ask for number 5 first. Principle: AI gathers and drafts, systems with guardrails execute, and nothing reaches a customer without a quality check.

## Worked example

A landscape design tech client started with no outbound. The build: ICP fixed on landscaping and hardscaping firms, 69,204 accounts from Google Maps, 19 data points each, scored on fit plus six intent signals (outsourced design work, hiring, complaints, portfolio activity, paid ads, software adoption), then email and calling against the highest scores first. Result: 73,727 touchpoints and 53 meetings in 50 days. The scored list stays as an asset for later quarters.
