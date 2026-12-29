# Housing skills

**Affordable housing rules your AI assistant can cite, and you can check.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Version 0.1.0](https://img.shields.io/badge/version-0.1.0-informational)](CHANGELOG.md)
[![Format and link check](../../actions/workflows/check.yml/badge.svg)](../../actions/workflows/check.yml)

Six plain-text skills for people who build and run affordable housing in the United States. Each covers a job where a mistake costs real money: a construction draw, a purchase made too early, a tenant who has to move, a file that fails review.

## Read a case or install a skill

**Just reading?** Open [relocation, Case 5](skills/relocation/cases.md#case-5-a-temporary-move-runs-past-12-months). Decide what Sam is owed before you read the answer.

**Using an AI assistant?** First get the files. Click the green **Code** button near the top of this page, choose **Download ZIP**, and unzip it on your computer. Then follow the steps for your assistant. These use the relocation skill; the others work the same way.

**Claude on the web or desktop (no terminal needed).** Open the `skills` folder, compress the whole `relocation` folder into a ZIP file, and upload that file as a skill. Code execution has to be on. [Anthropic's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows where to click. Then describe your situation in a chat.

**[Claude Code](https://code.claude.com/docs/en/skills).** Open a terminal in the unzipped folder (macOS or Linux) and run:

```bash
mkdir -p ~/.claude/skills && cp -R skills/relocation ~/.claude/skills/
```

Then type `/relocation`, or describe your situation.

**[Codex](https://learn.chatgpt.com/docs/build-skills).** Same folder, different destination:

```bash
mkdir -p ~/.agents/skills && cp -R skills/relocation ~/.agents/skills/
```

Then type `$relocation`, or describe your situation.

Ask the assistant to name the rule numbers it used, then open those sources. Keep tenant names, income records and other private data out of any tool your organization has not approved.

## The skills

| Skill | The question it helps with | Rules | Cases |
|---|---|---|---|
| [Draws and cost to complete](skills/draws-and-cost-to-complete/SKILL.md) | What is payable on this draw, and is there enough left to finish? | 39 | 14 |
| [Federal money timing](skills/federal-money-timing/SKILL.md) | What can we sign, buy or start before HUD's environmental release? | 37 | 13 |
| [Relocation](skills/relocation/SKILL.md) | Who is displaced, what notices are due and what is owed? | 28 | 13 |
| [Compliance files](skills/compliance-files/SKILL.md) | Will this tax credit tenant file and unit hold up? | 37 | 18 |
| [Form 8609 package](skills/form-8609-package/SKILL.md) | What is missing before we ask for the 8609? | 36 | 12 |
| [Construction wages](skills/construction-wages/SKILL.md) | Do prevailing wages apply, and which wage decision? | 26 | 14 |

In each folder, `SKILL.md` has the steps, `rules.md` has each rule with its source, and `cases.md` has worked examples with the arithmetic shown. The skills are text only. There is nothing to run and no account to create for this project.

## An example

From [relocation, Case 5](skills/relocation/cases.md):

> Sam moves out for repairs on a HOME job. The owner has paid $1,400 for the move and $300 a month in extra rent. At month 12 the work needs four more months. Sam's estimated permanent rental assistance is $8,400.

**Offer $8,400, plus eligible permanent moving costs.** Past 12 months Sam is treated as permanently displaced, and the $5,000 of temporary help already paid is not deducted ([rule R7](skills/relocation/rules.md#r7-temporary-moves), with its links to 49 CFR 24.202 and 24 CFR 92.353). Sam may choose in writing to keep waiting after being told these rights in writing.

## Found something wrong? Tell us

If you do this work, you know things the regulations do not say. A rule number and one sentence is plenty: email leonfields@makeseleven.com or, if you have a GitHub account, [open an issue](../../issues/new/choose). [CONTRIBUTING.md](CONTRIBUTING.md) says what happens next.

Good places to start:

- **Draws:** do practice entries P1 to P13 match how your lender works?
- **Compliance files:** which asset threshold does your state accept today (R9)?
- **Form 8609:** what does your agency accept as proof of the 10-year rule (F89-36)?

Each `rules.md` ends with its own open questions: [draws](skills/draws-and-cost-to-complete/rules.md#open-questions), [federal money timing](skills/federal-money-timing/rules.md#open-questions), [relocation](skills/relocation/rules.md#open-questions), [compliance files](skills/compliance-files/rules.md#open-questions), [Form 8609](skills/form-8609-package/rules.md#open-questions), [construction wages](skills/construction-wages/rules.md#open-questions).

## Before you rely on it

This is not legal, tax or accounting advice. The agency, the lender, the owner and their advisors decide, so open the linked source.

- "Source checked" with a date means the entry was compared with its linked source on that date.
- Entries labeled practice have no source. Entries or facts labeled UNVERIFIED could not be confirmed.
- Coverage is mostly federal. State agencies are often stricter.

## Who maintains this

I'm Leon Fields. I run a small consulting firm that also builds housing software, and corrections accepted here may improve that software. They stay public here for anyone to use.

## License

[MIT](LICENSE). Quotes from federal sources, and linked documents, are not ours to license.
