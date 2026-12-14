# GTM

Use GTM when you want your agent to plan, build, or fix B2B outbound. Give it the company and the problem in your own words.

> Use gtm to work out why this campaign is failing. 12,000 contacts, 2 sends each, 41 replies, 3 positive, 1.8% bounce.

That's a complete prompt. The skill finds the stage that is holding you back, reads only the reference for that stage, and gives you the artifact: the list spec, the prompt, the email variants, the forecast, or the diagnosis.

## Install

Run this from your project and choose Codex, Claude Code, or both.

```sh
npx skills add Dishant1804/gtm --skill gtm
```

You can ask for the skill by name or invoke it with `$gtm` in Codex and `/gtm` in Claude Code. The manual install only needs Git. [Installation guide](docs/installation.md)

## Make it your go-to for outbound

Put a line like this in your project instructions. Use `AGENTS.md` for Codex or `CLAUDE.md` for Claude Code.

> When I ask for leads, prospect lists, cold emails, or campaign analysis, use `gtm`.

Keep your offer, best customers, proof points, and deal size in a `gtm-context.md` file. The skill reads it first, so you don't repeat yourself.

## What it covers

| Stage | What you get |
| --- | --- |
| **Research and offer** | ICP brief, market size, ranked offers |
| **Data** | Sources, qualification prompt, enrichment order, buying signals |
| **Infrastructure** | Domain and inbox counts, warmup plan, monitoring |
| **Messaging** | Email variants, spintax, test plan |
| **Operations** | Launch settings, metrics, diagnosis |
| **Replies and RevOps** | Reply templates, show-rate sequence, reply agent design |
| **Compliance** | Opt-out, postal address, and sender rules to check before launch |

```text
/gtm build an ICP brief for a payroll tool for restaurants
/gtm write 4 cold email variants for heads of ops at 50-200 person logistics firms
/gtm how many inboxes do I need for 2,000 emails a day?
/gtm why did replies drop from 3% to 0.4% this week?
```

[More examples](docs/examples.md)

## What comes back

Forecasts come as a range, with the assumptions listed. Email drafts keep a `{{PLACEHOLDER}}` wherever proof is missing, because the skill does not invent case studies or numbers. It asks before it sends, calls, buys, or writes to a CRM.

## What's inside

The agent loads only the files it needs.

[Research and offer](references/research-and-offer.md) · [Data](references/data.md) · [Infrastructure](references/infrastructure.md) · [Messaging](references/messaging.md) · [Operations](references/operations.md) · [Replies and RevOps](references/replies-and-revops.md) · [Compliance](references/compliance.md) · [Learning path](references/learning-path.md)

Two scripts handle the parts that should not be guessed. Both need only Python 3.

```sh
python3 scripts/gtm_math.py funnel --contacts 60000 --deal-size 12000
python3 scripts/gtm_math.py capacity --sends-per-day 2000
python3 scripts/gtm_math.py coverage --tam 40000 --sends-per-day 2000
python3 scripts/lint_email.py drafts.txt
```

## Dig in

The method and benchmarks are adapted from *How to Master GTM Engineering* by Will Breton. This skill is an independent condensed version. The compliance notes, scripts, and several corrections are additions.

The benchmarks are one agency's self-reported results. Use them as starting points, then replace them with your own numbers. The compliance notes are a checklist, not legal advice.

Found a campaign the skill handles badly? A prompt, what happened, and what a better answer would do are enough to get started. [Contributing](CONTRIBUTING.md)

[MIT License](LICENSE)
