# Campaign operations

Contents: settings, metrics, diagnosis, variant audit, checklists.

## Launch settings

| Setting | Value | Why |
|---|---|---|
| Open tracking | Off | The pixel hurts placement, and open rate is unreliable |
| Plain text | On | No HTML, images or attachments |
| Opt-out | Written line with a reply keyword | A keyword such as "banana" reads as conversation, and repeated "no" replies read as negative. Some sends also need one-click unsubscribe: see `compliance.md` |
| Auto-replies in stats | On | Out-of-office replies hold useful data |
| Days | Monday to Friday, recipient time zone | |
| Start time | Random, not on the hour | Others start at 9:00 |
| Follow-ups | One, after 2-3 days, same thread | |

Honor any clear opt-out, not only the keyword.

## Metrics

| Metric | Healthy | Diagnoses |
|---|---|---|
| Reply rate | Over 1% | Deliverability |
| Positive reply rate | Trend | Offer and messaging |
| Bounce rate | Under 3% | List quality |
| Contact-to-lead | Under 500:1 | The whole machine |

Use one denominator throughout. State whether a rate is per contact or per send.

## Diagnosis

Work from the top and stop at the first failure.

| Evidence | Likely cause | Next action |
|---|---|---|
| Reply rate under 0.5%, or a sudden drop | Deliverability | Run a placement test before touching copy. Check DNS, blocklists and recent volume changes |
| Bounces over 3% | List | Pause, re-verify, then check accounts |
| Good placement, low replies | List fit | Read 50 random contacts by hand. Would each one plausibly buy? |
| Replies arrive, few positive | Offer | Run the offer audit in `research-and-offer.md`. Read the negative replies |
| One segment or variant works | Mix | Move volume to the winner |
| Slow fade after 4-6 weeks | Copy fatigue | Rotate to a new angle |
| Positive replies, few meetings | Reply handling | See `replies-and-revops.md`. Measure time to first response |
| Meetings booked, few held | Show rate | Add the pre-call sequence |

Check the sample before you conclude. Under about 1,000 contacts, zero leads can be bad luck: at a true rate of 1 in 500, 500 contacts give zero leads about 37% of the time.

**Diagnosis output**: the bottleneck, the evidence, one change to make now, and the number that will show it worked.

## Variant audit

Inside a good campaign, one of four variants often produces most leads. Compare **contacts per lead by variant**, stop the losers, and move volume to the winner. Check that each variant has enough contacts first.

## Before launch

- ICP, offer and proof confirmed by the user
- 50 random rows read by hand
- Emails verified, suppression list applied, customers and open deals removed
- Merge fields tested, including empty values
- Warmup complete, placement test passed
- Compliance checklist passed
- Someone owns replies, with a 5-minute target
- Test send received and read on a phone
- User approved the audience, count and copy

## Monthly

- Compare contact-to-lead per campaign with its benchmark
- Audit variants and stop losers
- Placement test every account, replace decaying ones
- Audit the list, then accounts, where bounces exceed 3%
- Rotate copy older than 4-6 weeks
- Build next month's list
