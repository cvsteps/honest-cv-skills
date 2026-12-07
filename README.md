# Honest CV skills: write a CV from your own words, with agent skills

Changing careers is hard enough without a CV full of claims you can't stand behind. These four agent skills (`SKILL.md` format, for Claude, Codex and other agents that read it) write a CV **only from what you tell the agent**, tag every line with the statement it came from, and list what's missing instead of inventing it.

![Every CV line points back to your words](docs/trace-flow.svg)

## The four skills

| Skill | What it does |
|---|---|
| [honest-cv-from-your-words](skills/honest-cv-from-your-words/SKILL.md) | Interview, then a CV where each bullet carries a source tag like `[S3]`; a MISSING list for facts you haven't given |
| [tailor-cv-to-job-post](skills/tailor-cv-to-job-post/SKILL.md) | Reorder and reword true lines for one post; evidence table; real gaps stay gaps |
| [application-email-in-your-voice](skills/application-email-in-your-voice/SKILL.md) | Under 120 words, sounds like you, no flattery or promises; you send it |
| [read-job-post](skills/read-job-post/SKILL.md) | Must-haves, nice-to-haves, knock-outs and questions to ask |

## Install

```bash
npx skills add cvsteps/honest-cv-skills
```

Or copy the folders in `skills/` into your agent's skills directory (for Claude Code: `~/.claude/skills/`).

## Check the trace yourself (offline)

`scripts/trace_check.py` fails any CV bullet with no source tag, or a tag that isn't in your sources:

```bash
python3 scripts/trace_check.py examples/cv.md examples/sources.md          # passes
python3 scripts/trace_check.py examples/cv_with_invention.md examples/sources.md
```

```text
line 2: no source tag: - Increased parent satisfaction by 40%
line 3: [S9] not in sources: - Led a team of 12 [S9]
2 problem(s)
```

The example person (Maya, a teacher moving into customer success) is invented.

## What these skills will not do

Invent employers, dates, tools, numbers or results; add hidden text or instructions to an AI reader; stuff keywords; promise a job, interview, reply or ATS pass.

## Related

[honest-ats-check](https://github.com/cvsteps/honest-ats-check) makes a true CV easier for software to read. [fair-resume-screen](https://github.com/cvsteps/fair-resume-screen) is the recruiter's side.

## About

Built by [Vlad Yasinski](https://www.linkedin.com/in/vlad-yasinski-ua5er/) ([Telegram](https://t.me/ua5er), support@cvsteps.com) beside [CV Steps](https://cvsteps.com): a CV written only from your own answers, with live posts from open job boards. This repo is a small standalone version of the idea, not the product. Code: MIT. Docs: CC BY 4.0. The CV Steps name and logo are not MIT. See [CONTRIBUTING](CONTRIBUTING.md).
