# Installation and platform mapping

## With the Skills CLI

Run from the target project. The Skills CLI requires Node.js 22.20 or later.

```sh
npx skills add Dishant1804/gtm --skill gtm
```

Select the clients that should discover it. The tool can install for more than one client. [Skills CLI installation reference](https://github.com/vercel-labs/skills#install-a-skill)

## Manual installation

Clone the repository.

```sh
git clone https://github.com/Dishant1804/gtm.git
```

For a reproducible install, add `--branch <published-tag> --single-branch` to the clone command.

The installable directory is named `gtm`. Choose one location per host to avoid duplicate discovery. For upgrades, review the new bundle and replace the installed copy deliberately.

## OpenAI Codex

Codex discovers repository and user skills in `.agents/skills/`. For a project-local install:

```sh
gtm_src=/absolute/path/to/gtm
gtm_dest=.agents/skills/gtm
test ! -e "$gtm_dest" && mkdir -p "$gtm_dest" &&
  cp "$gtm_src/SKILL.md" "$gtm_src/LICENSE" "$gtm_dest/" &&
  cp -R "$gtm_src/references" "$gtm_src/scripts" "$gtm_dest/"
```

For a personal install use `~/.agents/skills/gtm` as the destination. Select `$gtm` in a session, or use that name in the prompt.

## Claude Code

Use the native project skill directory:

```sh
gtm_src=/absolute/path/to/gtm
gtm_dest=.claude/skills/gtm
test ! -e "$gtm_dest" && mkdir -p "$gtm_dest" &&
  cp "$gtm_src/SKILL.md" "$gtm_src/LICENSE" "$gtm_dest/" &&
  cp -R "$gtm_src/references" "$gtm_src/scripts" "$gtm_dest/"
```

For a personal install use `~/.claude/skills/gtm`. Invoke `/gtm` with your request. [Claude Code skills](https://code.claude.com/docs/en/skills)

## Other hosts and manual use

Copy the same named directory into the host's Agent Skills discovery root. If the host can read files but lacks discovery, ask it to read `SKILL.md` and the references it calls for. The [Agent Skills specification](https://agentskills.io/specification) defines the bundle format.

The scripts need Python 3 and permission to run it. Without that, the references still work, but check arithmetic and word counts by hand.
