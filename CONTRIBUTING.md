# Contributing

- Start from a real campaign or an observed failure. Include the prompt, what the agent did, and what a better answer would do.
- Remove names, emails, and other personal data from every example.
- Keep the entry point small. Put stage details in the relevant reference file.
- Do not invent benchmarks. Say where each number came from.
- Link a primary source for any change to `references/compliance.md`.
- Keep relative links working. The offline check fails on a broken link or a bad `SKILL.md` frontmatter.

Run the local checks before review.

```sh
python -m unittest discover -s tests -p 'test_*.py'
```

## Cut a release

Run the checks on the release commit. Create an annotated tag with `git tag -a vX.Y.Z -m "GTM vX.Y.Z"`. Push the tag. Tag pushes also run the checks. Keep tags fixed so past installs stay reproducible.
