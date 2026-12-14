# Compliance and sender rules

This file was added to the source guide, which does not cover law. It is a working checklist, not legal advice. Rules change, so check the linked sources, and recommend a lawyer for new countries, regulated industries or large volume.

## United States: email

CAN-SPAM applies to commercial email, including B2B ([15 U.S.C. 7704](https://www.law.cornell.edu/uscode/text/15/7704)). It does not require prior consent. Each message needs:

- Accurate sender information and a subject that does not mislead
- A clear way to opt out that works. A reply address qualifies, so the "reply banana" line can satisfy this if it is conspicuous
- Opt-outs honored within 10 business days. Suppress at once in practice
- **A valid physical postal address**. The source guide's templates omit it. Add it to the footer
- Clear identification as an advertisement or solicitation

Address harvesting can aggravate a message that already breaks these rules. Be strict when addresses are scraped.

## Gmail recipients

Google's [sender guidelines](https://support.google.com/a/answer/81126) cover mail to personal `@gmail.com` accounts:

- All senders: SPF or DKIM, valid DNS, spam rate below 0.3%
- More than 5,000 messages a day to Gmail accounts: SPF, DKIM **and** DMARC, plus **one-click unsubscribe headers and a visible unsubscribe link** for marketing mail

This conflicts with the source guide's "no unsubscribe link" setting when a campaign targets personal Gmail at that volume. The Google rule wins. Do not split domains to get under the threshold.

## UK and EU

- UK: the electronic mail consent rule does not apply to **corporate subscribers** (companies, LLPs). **Sole traders and some partnerships count as individuals** and need consent or a narrow exception ([ICO](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/)). This affects local trades lists directly.
- UK GDPR and EU GDPR still apply to named people. Document a lawful basis, say where the data came from, and honor objections.
- EU email consent rules differ by country, and some are strict even for B2B. Check each country before sending.

## Canada and elsewhere

Canada's CASL generally needs express or implied consent before a commercial message. Check the current rule before including Canadian contacts. For any other country, check first or exclude it.

## Calling

Do Not Call, autodialer, AI voice, calling-hour and recording-consent rules vary by country and by US state. Check them before dialing. Mobile numbers, prerecorded or AI voices, and sole traders carry the most risk.

## Pre-launch checklist

- Country recorded for every contact, unclear countries excluded
- Footer has company name, postal address and opt-out line
- Subject and every claim are true
- One suppression list shared by all campaigns, domains and channels
- SPF, DKIM and DMARC pass on each domain
- One-click unsubscribe added where Google requires it
- Source of each address recorded

Example footer:
```
{{Company legal name}}, {{postal address}}
If you'd rather not hear from me, reply "{banana|carrot|peanut}" and I'll take you off.
```
