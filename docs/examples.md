# Example prompts

Each prompt is complete. Add real numbers when you have them.

## Find who to target

```text
/gtm here are our closed-won deals from last year: deals.csv
Who should we go after first?
```

The agent looks for patterns in industry, size, buyer, and churn. You get a one-page ICP brief with filters, titles, disqualifiers, and open assumptions.

## Qualify a list

```text
/gtm write a qualification prompt for independent dental groups with 3 to 20 locations
```

You get a prompt with fit criteria, disqualifiers, score bands, and a no-data rule, plus a plan to test it on 50 records first.

## Write cold emails

```text
/gtm write cold emails to heads of ops at 50-200 person logistics firms
We cut invoice errors. Dream customer: a regional freight broker.
```

The agent writes variants across different offers and angles, checks them with `lint_email.py`, and lists the claims you must confirm.

## Plan sending capacity

```text
/gtm I want to reach 40,000 contacts every 90 days. What do I need to buy?
```

You get daily volume, inboxes, domains, reserve, monthly cost, and the days until full volume.

## Diagnose a campaign

```text
/gtm 12,000 contacts, 2 sends each, 41 replies, 3 positive, 1.8% bounce. What's wrong?
```

The agent checks deliverability, list, offer, then copy. You get the bottleneck, the evidence, one change to make, and the number that will show it worked.
