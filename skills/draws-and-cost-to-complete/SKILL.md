---
name: draws-and-cost-to-complete
description: Use when reviewing a construction draw (pay application or requisition) on a multifamily deal, or when someone asks "is there enough money left to finish?" Covers completed work, stored materials, retainage and rate changes, change orders, contingency, uncommitted costs, remaining loan and equity, interest, time, lien waivers, inspection and title updates.
license: MIT
metadata:
  version: "0.1.0"
  last_checked: "2026-12-26"
  jurisdiction: "United States. Mostly practice, with federal rules for HUD-insured loans and HOME funds. State lien, retainage and prompt-payment law is not covered."
---

# Draws and cost to complete

Most of this is practice, not law. The deal's own loan agreement, construction contract and partnership agreement decide what is owed and when. Federal rules apply only where the money brings them in. Every entry in [rules.md](rules.md) says which kind it is. Worked numbers are in [cases.md](cases.md).

## Two questions, kept apart

1. **What is payable on this draw?** Look at work done to date, what has been paid, and whether the paperwork is in.
2. **Is there enough money left to finish?** Look only at cash still to go out and cash still to come in.

A draw can be correct while the job is short of money.

## Ask for

- The pay application with its schedule of values, plus the previous one. Get the last paid amount from the lender's ledger, not the contractor's form.
- The construction contract and its retainage terms, including any rider that changes the rate, and the loan agreement's own retainage and balancing terms.
- The change order log: approved, priced but not approved, and disputed.
- The current budget by line, with paid to date and a forecast final cost for each line. Note which lines have a signed contract.
- Loan commitment, amount drawn, rate, day-count basis, maturity date, and what the interest reserve is meant to cover.
- The equity schedule: amount, date and conditions of each payment.
- A current schedule with a forecast finish date, and the inspector's latest report.
- Lien waivers for this draw and the last one, the list of subcontractors and suppliers, and the title update.
- Whether the loan is HUD-insured, and whether HOME or other federal funds are in the deal.

If a needed item is missing, name it and say what it could change. Do not fill the gap with a typical figure.

## Steps

### A. Check the draw

1. Fix one cutoff date. Every figure must be as of that date.
2. Compare each line with the inspector's report. Use the supported amount and show each reduction (P2).
3. Work it cumulatively (P1):
   - `gross to date = work in place + stored materials not yet installed`
   - `net earned = gross to date - retainage to date`
   - `payable now = net earned - all prior payments`
4. When stored material is installed, move it from stored to work in place. Never show it in both (P3).
5. If the retainage rate changed, find the words that say how. "Reduced to 5%" can mean three different payments (P4, case 2).
6. Include only approved change orders. List pending ones separately (P5).
7. Look for front-loading: early lines priced above what they cost, leaving late lines short (P6, B4).
8. Check waivers, title and inspection sign-off (P11, P12). Record each as received, missing or not required, with the document that says so.

### B. Check the money left

9. Choose the basis: **cash still to be paid as of the cutoff date**, before the current draw.
   `cash left to pay on a line = forecast final cost - paid to date`
   Retainage already withheld is unpaid, so it is already inside this number. Do not add it again (P7).
10. Add up the uses: construction contract, priced pending changes, costs with no signed contract, soft costs, fees due before the finish, and interest.
11. Forecast interest from today's balance, the draw schedule, the rate and the finish date. Use that forecast in place of the budget line. **Count it once** (P8).
12. Add up the sources: undisbursed loan, equity that will arrive in time, and project cash on hand. An interest reserve inside the loan is already in the undisbursed loan (P9).
13. `surplus or gap = sources - uses`, before any contingency.
14. Compare the surplus with the contingency the remaining work needs. Compare contingency used with percent complete, and explain why it was used (P10).
15. Repeat the test month by month. Money that arrives after the bill is due does not pay the bill (P9, case 7).
16. Test a later finish. Add interest, taxes, insurance and general conditions for the extra time, and check the loan maturity and funding deadlines (P13, M4).

### C. Apply federal rules if they apply

17. HUD-insured loan: H1 to H16. HOME funds: M1 to M5. Bank examiner guidance (B1 to B5) describes sound practice for lenders and does not bind a borrower.

## Hand back

- **Answer first:** enough, enough but thin, short by $X, or cannot tell yet.
- The payable amount, with each reduction and its reason.
- Remaining sources and uses in one table, with the cutoff date and basis stated.
- The month of the lowest cash position, if there is a schedule.
- The result if the finish is later.
- Open items, who can close each one, and the dollars at stake.
- Every assumption, and which rule entries were used. Say which are practice and which are law or program rules.

"Enough but thin" means sources cover uses but the surplus is below the contingency the remaining work needs. State where that contingency figure came from.

## Stop and call a professional

- **Construction or real estate attorney:** a recorded or threatened lien, waiver wording, state retainage or prompt-payment limits, withholding money, liquidated damages, default notices.
- **Architect, engineer or independent cost consultant:** percent complete, defects, a disputed change order, cost to finish.
- **Title company:** coverage of the next advance and lien priority.
- **Surety:** before cutting or releasing retainage on a bonded job, or adding time.
- **Lender, HUD or the HOME agency:** approval to change retainage, use contingency, move money between lines or fund a gap. The decision is theirs.
- **Tax advisor or CPA:** anything that changes credit basis, equity adjusters or cost certification.

This skill checks arithmetic and points to rules. It gives no legal, tax or accounting advice, and it does not approve a payment.
