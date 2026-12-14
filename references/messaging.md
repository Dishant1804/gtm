# Messaging

Contents: what the email must do, rules, CTAs, subjects, angles, six structures, spintax, generating variants, review, testing.

## What the email must do

The prospect skims for about five seconds and asks: Does this make me money? Have you done it for someone like me? Did you research us? Are you a real person? Is this a waste of time?

## Rules

| Rule | Detail |
|---|---|
| Length | 25-45 words ideal, 65 maximum. The weaker the offer, the shorter |
| Lead | A small offer they can accept, never the full service |
| Tone | A note to a coworker, fifth-grade reading level |
| First sentence | Carries a name, number or specific fact. It is also the preview text, which matters more than the subject |
| CTA | Soft or value, never a meeting request in a first email |
| Subject | 1-3 words, lowercase, no emojis or numbers |
| Em dashes | None |
| Format | Plain text. No links, images or attachments |

The footer (opt-out line, company name, postal address) sits outside the word count. See `compliance.md`.

## CTA

| Type | Example | Verdict |
|---|---|---|
| Value | "Want me to send it over?" | Best: you offer instead of asking |
| Soft | "Open to learning more?" | Works |
| Hard | "Do you have 15 minutes this week?" | Avoid in a first email |

## Subjects

Aim for "not bad" and move on. Good: `outbound`, `quick question`, `{{company_name}}`, or the plain topic such as `tiktok shop`. Avoid Title Case, urgency, guarantees, and any subject that misstates the content. Never put `re:` on a first email. It is fine on a real follow-up in the same thread.

## Angles

Stack two or three: **pain point**, **case study**, **no-brainer offer**, **unique data point** about them, **industry insight**. The no-brainer offer belongs in about 90% of emails.

## Six structures

Keep the shape and change the variables. Every claim must be true for this sender.

**1. Lead magnet + case study.** Strong proof in their vertical.
```
{{first_name}} - created a short deck for {{company_name}} covering the
{{system}} we used to help a {{similar company}} get {{result}} in {{timeframe}}.

Mind if I send it over?
```

**2. One-line front-end offer.** The source guide's best performer. Works only if the free offer is strong.
```
{{first_name}} - interested in a free {{sample}} for {{company_name}}?

P.S. built one for a {{similar company}} last month and {{true result}}.
```

**3. Direct offer + guarantee.** Only with a real guarantee.
```
{{first_name}} - interested in {{dream result}} for {{company_name}} in the next {{timeframe}}?

Asking since our {{mechanism}} guarantees {{result}} or {{risk reversal}}.

Worth a look?
```

**4. Pain point + solution.**
```
{{first_name}} - getting a lot of {{specific pain}}?

Our {{product}} {{what it does in plain words}}.

Want to see a 2 minute demo?
```

**5. Touchpoint + observed problem.** Needs a weakness you actually observed.
```
{{first_name}} - {{true touchpoint, e.g. signed up to your newsletter last week}}.

Noticed {{specific gap}}.

Want me to {{small fix}}? I've got a few ideas already.
```

**6. Market insight.** Strongest for high-value deals, and needs real research.
```
{{first_name}} - did you see {{recent event that affects them}}?

{{Consequence and time window}}.

Want me to walk you through how we're handling it for other {{peers}}?
```

## Spintax

Providers fingerprint repeated bodies. Vary the wording on each send:
```
{Hey|Hi} {{first_name}} - {noticed|saw} there's no welcome flow {running|set up} for {{company_name}}.
```
- Vary greetings, verbs and connectors.
- Keep every branch equal in meaning, length and quality. Read each branch in the full sentence.
- Keep `{{merge_fields}}` separate from `{spin|groups}`, and set a fallback for each field. Check the sequencer's own syntax.
- Spintax does not rescue a weak list or an unwanted message.

## Generate variants

1. Establish segment, headcount range, titles, and **one dream company** to write against. Writing to a named company forces concrete copy. Widen it afterwards.
2. Write 10 variants across different offers, angles and structures, not synonyms of one email.
3. Lint them: `python3 scripts/lint_email.py drafts.txt`. Separate emails with a line containing only `===`. An optional first line `Subject: ...` is checked too.
4. Keep the best 4 for split tests. State what each one tests.
5. List every placeholder and claim the user must confirm.

## Personalization

Most campaigns run none. Use it for relevance at the use-case level ("you handle after-hours calls for 12 locations"), not flattery ("loved your recent post"). Go broad first, find the winning segment, then tailor the use case. Fall back to the generic line when there is no verified fact.

## Follow-up

Send one, 2-3 days later, in the same thread. Email one brings about 60% of replies, so new contacts are a better use of volume. Use longer sequences only for a small TAM. Add something new instead of "bumping this".

## Reviewing an existing email

Give the rewrite first. Then list the main problems in order of impact: offer, relevance, CTA, length, style. If the offer is the problem, say so, because a rewrite will not fix it.

## Testing

Test the offer before the wording. Change one thing at a time. Send at least 500 contacts per variant, and 2,000 if the list allows. At 1 lead per 300 contacts, 500 contacts yield about 2 leads, so a 1 versus 3 split is noise. Use 500 to drop clear failures, and larger samples to name a winner. Rotate angles after 4-6 weeks, because replies fade even with spintax.
