# How every skill here is written

A skill is a folder with three files:

- `SKILL.md`: when to use it, what to ask for, the steps, what to hand back, and when to stop and call a professional. Keep it short.
- `rules.md`: each rule as its own entry.
- `cases.md`: at least eight worked cases. Include ordinary ones, edge cases, and two where the right answer is "not enough information."

Each rule entry has:

- the rule, in one or two plain sentences
- a citation to the exact paragraph, and a link to the primary source (statute, regulation or federal agency guide)
- the date it was read, and its effective date or "as of" date
- what changes it (state, year, funding source)
- what people get wrong
- a status: source checked with a date, or practice with no source checked. Add UNVERIFIED for anything that could not be confirmed.

## Rules for writers

1. Use primary sources only for rules. Mark anything else as practice, not law. If a source could not be opened, say so and mark it UNVERIFIED.
2. Give no legal, tax or accounting advice. Say who decides.
3. Show arithmetic step by step so code can repeat it.
4. Copy nothing from other people's skills or from copyrighted guides and forms (AIA forms, state plans with no reuse terms). Link to them. Federal works may be quoted.
5. Include nothing about any firm's product, customers, deals or private methods. Use invented names only.
6. In the frontmatter (the block at the top of `SKILL.md`), give the name, description (when to use it) and license, then version, last_checked and jurisdiction under metadata. Use plain words and American spelling.
7. Run `python3 scripts/check.py` before you send a change.
