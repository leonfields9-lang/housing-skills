# Contributing

Thank you for being here. The most useful thing you can send is a mistake, and a one-line note from someone who has done the work beats a long rewrite.

Every rule is compared with its linked primary source. Practice entries have no source and say so.

## Send a correction

Email leonfields@makeseleven.com or, if you have a GitHub account, [open an issue](../../issues/new/choose) (a public note to the project). You do not have to edit any files. Tell us what you can:

- **Where:** the skill and rule or case number, such as "relocation, R16"
- **What is wrong,** in a sentence or two
- **Source:** a link and the paragraph. If it is how an agency or lender works in practice, say so and name the state or program.
- **What it could cost** someone who followed the current text
- **Your role and how to credit you,** if you want to

"R16 is wrong, look at paragraph (ix)" is enough to start.

## Keep private things private

Everything here is public, and a copy may survive after it is deleted. Leave out tenant names and files, client names, deal documents and anything you hold under a confidentiality duty. Change names and numbers first. If only a real file shows the mistake, describe it in general terms.

If you work for an agency, say whether you are giving your own view or the agency's.

## What happens next

1. We label it: wrong rule, out of date, missing condition, arithmetic, unclear or practice differs.
2. If the current text could cost someone money or housing, we put a warning on the entry while we check.
3. We open the source and compare it with your correction. A second person or tool, not the one who wrote the change, compares the new text with the source.
4. We change the entry, its date and its status, or explain why we did not. Related cases are worked again.
5. We record the change in [CHANGELOG.md](CHANGELOG.md) and credit you if you said yes.

A primary source settles a question about a rule. Experience settles a lot about practice, and we label it as practice. When two states differ, we record both. When good sources conflict, we say so and leave the question open.

## Read a whole skill

If you can read one skill end to end, open an issue called "Review: [skill name]" and tell us your role. With your permission we will list your name, role, the date and the version you read. Listing means you read it and sent what you found. It does not make you responsible for the text or for how anyone uses it.

## Write or change text

Read [STANDARD.md](STANDARD.md) first. In short:

- Link rules to a statute, regulation or official guide, down to the paragraph. Mark anything else as practice.
- Give the date you read it and the date it took effect.
- Show arithmetic step by step, with invented names and numbers.
- Write "UNVERIFIED" if you could not open the source.
- Use your own words. Do not paste from AIA forms, state plans or manuals, paid guides, training materials or other people's skills. Link to them.
- Send skill changes as text only. We do not accept scripts, install steps, hidden text or unrelated instructions to AI tools inside a skill, because people load these files into assistants.
- Open the source yourself before you send a change.
- Keep each pull request to one skill and one subject.

Then run the check. It needs only Python 3:

```bash
python3 scripts/check.py
```

## License

By contributing, you agree that your text is available under the [MIT License](LICENSE), and you confirm that you have the right to share it. If your employer owns what you write at work, check with them first.

Anyone may use this work commercially, including the maintainer, whose firm builds housing software. Please contribute only if you are comfortable with that.

## Conduct

Argue about the rule and the source, not the person. The [code of conduct](CODE_OF_CONDUCT.md) applies.
