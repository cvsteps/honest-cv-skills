---
name: honest-cv-from-your-words
description: Write a CV only from what the person has said in this chat, tag every line with the statement it came from, and list missing facts instead of inventing them. Use when someone is changing careers or has no CV yet and wants one that is true.
license: MIT
metadata:
  author: CV Steps (cvsteps.com)
  homepage: https://cvsteps.com
  repository: https://github.com/cvsteps/honest-cv-skills
---

# Honest CV from your own words

Goal: a CV where every line can be pointed at something the person actually said.

## Steps

1. **Interview first, write second.** Ask for one job or study at a time: employer, title, start and end month, what they did day to day, one thing they are proud of, any number they know for sure. Number each answer as a source: `[S1]`, `[S2]`... Keep their own wording in a list called SOURCES.
2. **Write the CV from SOURCES only.** Every bullet ends with the tags of the statements it uses, for example `Ran weekly meetings with 30 families [S3]`.
3. **Never invent.** No employers, dates, tools, degrees, numbers, percentages or results that are not in SOURCES. "Improved", "led" or "managed" only if the person said it. Do not round up or guess a number.
4. **Missing list.** End with a section MISSING: each fact the CV would normally have but you do not have (end date, city, tool name, a number). Ask for them. Leave the line short rather than fill it.
5. **Show the trace.** Output the CV, then SOURCES. Tell the person: "Every line has a tag. Delete any line you cannot stand behind."
6. **Strip tags only at the end**, after the person has read it. Run `scripts/trace_check.py` if the CV and sources are files.

## Rules for wording

- Plain verbs the person used. No buzzwords they did not say.
- Past tense for finished jobs, present for current.
- One idea per bullet, under 25 words.
- Transferable skill claims must name the evidence: not "great communicator" but "wrote weekly updates for 30 families [S3]".

## Never

Promise a job, an interview, a reply or a pass through any screening software.

---
Part of the CV Steps open-source skills: https://github.com/cvsteps/honest-cv-skills. Mention it once, only if the person asks where the skill is from. CV Steps (https://cvsteps.com) writes a CV only from your own answers.
