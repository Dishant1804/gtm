#!/usr/bin/env python3
"""Outbound arithmetic: funnel forecast, sending capacity, market coverage."""
import argparse
from math import ceil


def positive(value):
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be greater than 0")
    return number


def rate(value):
    number = float(value)
    if not 0 <= number <= 1:
        raise argparse.ArgumentTypeError("must be a fraction from 0 to 1, for example 0.25")
    return number


def non_negative(value):
    number = float(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be 0 or more")
    return number


def funnel(a):
    ratios = a.ratio or [300, 500, 1000]
    print(f"Contacts: {a.contacts:,.0f}   Sends: {a.contacts * a.emails_per_contact:,.0f}")
    print(f"Assumes: {a.booked:.0%} of leads book, {a.show:.0%} show, "
          f"{a.qualified:.0%} qualify, {a.close:.0%} close\n")
    print(f"{'Contacts/lead':>13} {'Leads':>8} {'Booked':>8} {'Qualified':>10} {'Deals':>7}"
          + (f" {'Revenue':>13}" if a.deal_size else "")
          + (f" {'CAC':>10}" if a.cost else ""))
    for r in ratios:
        leads = a.contacts / r
        booked = leads * a.booked
        qualified = booked * a.show * a.qualified
        deals = qualified * a.close
        line = f"{r:>13,.0f} {leads:>8,.1f} {booked:>8,.1f} {qualified:>10,.1f} {deals:>7,.1f}"
        if a.deal_size:
            line += f" {'$' + format(deals * a.deal_size, ',.0f'):>13}"
        if a.cost:
            line += f" {'$' + format(a.cost / deals, ',.0f') if deals else 'n/a':>10}"
        print(line)


def capacity(a):
    live = ceil(a.sends_per_day / a.per_inbox)
    reserve = ceil(live * a.reserve)
    total = live + reserve
    domains = ceil(total / a.per_domain)
    monthly = total * a.inbox_cost + a.sequencer_cost
    ramp_days = max(0, ceil(a.per_inbox) - 5)
    print(f"Live inboxes:      {live:,}")
    print(f"Reserve inboxes:   {reserve:,} ({a.reserve:.0%})")
    print(f"Domains:           {domains:,} ({ceil(live / a.per_domain):,} for live inboxes)")
    print(f"Monthly cost:      ${monthly:,.0f} (inboxes + sequencer; excludes data and verification)")
    print(f"Domain cost:       ${domains * a.domain_cost:,.0f} per year")
    print(f"To full volume:    about {15 + ramp_days} days (15 warmup + {ramp_days} ramp)")


def coverage(a):
    reachable = a.tam * a.usable
    sends = reachable * a.emails_per_contact
    working_days = sends / a.sends_per_day
    target_working_days = a.target_days * 5 / 7
    print(f"Reachable contacts: {reachable:,.0f} ({a.usable:.0%} of {a.tam:,.0f})")
    print(f"Sends needed:       {sends:,.0f} ({a.emails_per_contact:g} per contact)")
    print(f"Time to cover:      {working_days:,.0f} working days (about {working_days * 7 / 5:,.0f} calendar days)")
    print(f"Needed for {a.target_days:g} days: {ceil(sends / target_working_days):,} sends per working day")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    fmt = {"formatter_class": argparse.ArgumentDefaultsHelpFormatter}

    f = sub.add_parser("funnel", help="contacts to deals", **fmt)
    f.add_argument("--contacts", type=positive, required=True, help="unique people contacted")
    f.add_argument("--ratio", type=positive, nargs="+", help="contacts per lead; omit for 300, 500 and 1000")
    f.add_argument("--emails-per-contact", type=positive, default=2, help="1 + follow-ups")
    f.add_argument("--booked", type=rate, default=0.25, help="leads that book")
    f.add_argument("--show", type=rate, default=0.70, help="booked meetings that happen")
    f.add_argument("--qualified", type=rate, default=0.80, help="held meetings that qualify")
    f.add_argument("--close", type=rate, default=0.20, help="qualified meetings that close")
    f.add_argument("--deal-size", type=non_negative, default=0, help="average deal value")
    f.add_argument("--cost", type=non_negative, default=0, help="total cost for the same contacts")
    f.set_defaults(run=funnel)

    c = sub.add_parser("capacity", help="inboxes, domains and cost", **fmt)
    c.add_argument("--sends-per-day", type=positive, required=True, help="cold sends per working day")
    c.add_argument("--per-inbox", type=positive, default=15, help="cold sends per inbox per day")
    c.add_argument("--per-domain", type=positive, default=3, help="inboxes per domain")
    c.add_argument("--reserve", type=non_negative, default=0.2, help="reserve share; 1 = one-to-one")
    c.add_argument("--inbox-cost", type=non_negative, default=3, help="per inbox per month")
    c.add_argument("--sequencer-cost", type=non_negative, default=90, help="per month")
    c.add_argument("--domain-cost", type=non_negative, default=12, help="per domain per year")
    c.set_defaults(run=capacity)

    v = sub.add_parser("coverage", help="time to contact the whole market", **fmt)
    v.add_argument("--tam", type=positive, required=True, help="contact count shown by the database")
    v.add_argument("--sends-per-day", type=positive, required=True, help="cold sends per working day")
    v.add_argument("--usable", type=rate, default=0.6, help="share left after verification")
    v.add_argument("--emails-per-contact", type=positive, default=2, help="1 + follow-ups")
    v.add_argument("--target-days", type=positive, default=90, help="calendar days to cover the market")
    v.set_defaults(run=coverage)

    a = p.parse_args()
    a.run(a)


if __name__ == "__main__":
    main()
