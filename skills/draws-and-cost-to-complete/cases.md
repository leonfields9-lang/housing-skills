# Worked cases: draws and cost to complete

All names and numbers are invented. Amounts are in dollars. Rule numbers point to [rules.md](rules.md). "Practice" cases show arithmetic; the deal documents still decide. Arithmetic in every case checked 2026-12-26.

| # | Case | Kind |
|---|---|---|
| 1 | A plain monthly draw | ordinary |
| 2 | Retainage drops from 10% to 5% | edge |
| 3 | Stored windows get installed | edge |
| 4 | Is there enough to finish? | ordinary |
| 5 | The same job finishes 60 days late | ordinary |
| 6 | Contingency is going faster than the work | ordinary |
| 7 | Enough in total, short in month 3 | edge |
| 8 | The inspector disagrees | ordinary |
| 9 | A missing waiver and a recorded lien | edge |
| 10 | HUD's two interest tests | edge |
| 11 | HOME pays a share of a draw with retainage | edge |
| 12 | HUD final retainage release | edge |
| 13 | "We're 55% billed with 45% of the loan left" | not enough information |
| 14 | "Retainage goes to 5% now. How much do we release?" | not enough information |

---

## Case 1. A plain monthly draw (P1, P5)

Alder Row. Contract 9,000,000. Approved changes 120,000. Work in place to date 3,900,000. Stored 180,000. Retainage 10%. Prior payments 3,015,000. A change priced at 45,000 is not approved.

```
revised contract   = 9,000,000 + 120,000            = 9,120,000
gross to date      = 3,900,000 + 180,000            = 4,080,000
retainage to date  = 4,080,000 x 10%                =   408,000
net earned         = 4,080,000 - 408,000            = 3,672,000
payable now        = 3,672,000 - 3,015,000          =   657,000
```

Balance to finish after this payment, two ways:

```
contract - net earned             = 9,120,000 - 3,672,000 = 5,448,000
work left + retainage held        = 5,040,000 + 408,000   = 5,448,000
```

**Answer:** 657,000, if waivers, title and inspection clear. The 45,000 is not payable. Carry it in the cost forecast.

## Case 2. Retainage drops from 10% to 5% (P4, H2)

Birch Landing. Contract 10,000,000. Last month gross 4,800,000, retainage 480,000, paid 4,320,000. This month gross to date is 5,600,000. The rate falls to 5% at 50%, which is 5,000,000.

| Method | Retainage to date | Net earned | Payable now |
|---|---|---|---|
| Reset to 5% of everything | 5,600,000 x 5% = 280,000 | 5,320,000 | **1,000,000** |
| Going forward, whole period at 5% | 480,000 + 800,000 x 5% = 520,000 | 5,080,000 | **760,000** |
| Going forward, split at 5,000,000 | 480,000 + 200,000 x 10% + 600,000 x 5% = 530,000 | 5,070,000 | **750,000** |
| A different contract term: nothing withheld after 50% (split, 0%) | 480,000 + 200,000 x 10% = 500,000 | 5,100,000 | **780,000** |

Check on the reset: new work at 5% is 760,000, plus 240,000 released from the 480,000 held, for 1,000,000.

**Answer:** if the contract says only "drops to 5%," the first three rows are the candidates, and the spread is 250,000. The fourth applies only if the contract stops withholding altogether. Read the contract, the loan agreement and any rider, and get lender and surety consent. The total cost to finish does not change. Only the timing does, and the lender now holds less protection. On a HUD-insured loan, get HUD's written answer on the reset.

## Case 3. Stored windows get installed (P3, H4)

Cedar Flats. Last month: work in place 2,000,000, stored 240,000. This month 150,000 of stored windows were installed and 60,000 of new material arrived. Work in place is now 2,410,000, which includes the installed windows. Retainage 10%.

```
stored to date     = 240,000 + 60,000 - 150,000     =   150,000
gross to date      = 2,410,000 + 150,000            = 2,560,000
gross last month   = 2,000,000 + 240,000            = 2,240,000
payable now        = (2,560,000 - 2,240,000) x 90%  =   288,000
```

The contractor's form left stored material at 300,000. That makes gross 2,710,000 and the payment 423,000.

**Answer:** pay 288,000. The form would overpay 135,000 (150,000 x 90%). Also check that labor to install the last 150,000 is still in the budget.

## Case 4. Is there enough to finish? (P7, P8, P9, P10)

Dogwood Court, 84 homes. Cutoff is the day after the last payment. The next draw has not been paid.

**Construction contract**

```
original contract + approved changes = 14,000,000 + 260,000 = 14,260,000
gross to date 8,540,000; retainage 10% = 854,000; paid        =  7,686,000
cash left on the contract = 14,260,000 - 7,686,000            =  6,574,000
check: work left 5,720,000 + retainage 854,000                =  6,574,000
```

**Interest:** forecast average balance 13,000,000, rate 7.20%, 240 days to the end of the reserve period, 360-day year.

```
13,000,000 x 0.072 x 240 / 360 = 624,000
```

**Uses still to be paid**

| Item | Amount |
|---|---|
| Construction contract, including retainage | 6,574,000 |
| Priced change, likely to be approved | 95,000 |
| Furniture and signs, no signed contract, quoted (budget 250,000) | 310,000 |
| Soft costs (forecast 2,150,000 − paid 1,600,000) | 550,000 |
| Developer fee due before the finish | 200,000 |
| Interest | 624,000 |
| **Total** | **8,353,000** |

**Sources**

| Item | Amount |
|---|---|
| Undisbursed loan (16,000,000 − 10,600,000), including the interest reserve | 5,400,000 |
| Equity due before the finish | 3,100,000 |
| Project cash on hand, not committed | 45,000 |
| **Total** | **8,545,000** |

```
surplus before contingency = 8,545,000 - 8,353,000 = 192,000
```

The lender in this example wants contingency of 5% of the contract work left: 5,720,000 x 5% = 286,000. The surplus is 94,000 below that.

**Answer:** enough, but thin. The 5% is this lender's term and not a general rule.

**Three mistakes that change the answer**

- Adding retainage again: uses rise by 854,000 and the job looks 662,000 short.
- Adding the unspent interest budget (610,000) to the interest forecast: the job looks 418,000 short.
- Listing the 610,000 interest reserve as a source beside the undisbursed loan: the surplus looks like 802,000.

## Case 5. The same job finishes 60 days late (P13)

Dogwood Court again. The loan would be at 15,800,000 in the extra period. The owner owes general conditions of 55,000 a month. Taxes and insurance run 14,000 a month.

```
extra interest            = 15,800,000 x 0.072 x 60 / 360 = 189,600
extra general conditions  = 55,000 x 2                     = 110,000
extra taxes and insurance = 14,000 x 2                     =  28,000
cost of delay                                              = 327,600
192,000 - 327,600                                          = -135,600
```

**Answer:** short by 135,600 with no contingency at all, and 421,600 short of the lender's 286,000 cushion. If the contractor caused the delay, the 110,000 may not be the owner's cost, and liquidated damages may be owed. Neither is cash until agreed or withheld under the contract. Check loan maturity and equity dates against the new finish.

## Case 6. Contingency is going faster than the work (P10)

Elm Terrace. Contract 10,000,000, 45% in place. Contingency 600,000, of which 390,000 is used. A pending change of 80,000 will likely be charged to it.

```
contingency used         = 390,000 / 600,000            = 65%
straight-line projection = 390,000 / 0.45               = 866,667   (266,667 over)
free contingency         = 600,000 - 390,000 - 80,000   = 130,000
work left                = 10,000,000 x 55%             = 5,500,000
free as a share of work left = 130,000 / 5,500,000      = 2.36%
```

Now look at cause. 240,000 went to rock removal, and the ground work is finished. The other 150,000 came from drawing conflicts that keep happening.

```
projected use = 240,000 + 150,000 / 0.45 = 573,333   (26,667 left, before the pending 80,000)
with the pending 80,000 as an added one-time item = 653,333   (53,333 over)
```

**Answer:** a real warning, though smaller than the straight line suggests. Ask for a review of the remaining drawings and the unsigned trades before allowing more use. If the pending 80,000 is itself a drawing conflict, it may already be in the projection; ask.

## Case 7. Enough in total, short in month 3 (P9)

Fir Commons. All bills fall due over four months. Loan left 2,200,000. Equity of 600,000 arrives in month 4, and 700,000 arrives at stabilization in month 10.

| Month | Uses | Uses, running total | Sources available, running total | Position |
|---|---|---|---|---|
| 1 | 900,000 | 900,000 | 2,200,000 | 1,300,000 |
| 2 | 900,000 | 1,800,000 | 2,200,000 | 400,000 |
| 3 | 700,000 | 2,500,000 | 2,200,000 | **−300,000** |
| 4 | 800,000 (mostly retainage) | 3,300,000 | 2,800,000 | **−500,000** |

Total sources 3,500,000 − total uses 3,300,000 = 200,000 surplus on paper.

**Answer:** short. The gap opens in month 3 and reaches 500,000 in month 4. Possible fixes are earlier equity, a bridge loan or owner cash. Each needs someone's written consent, and a bridge adds its own interest and fees to uses.

## Case 8. The inspector disagrees (P2, P6, B4)

Gum Street Homes. The drywall line is 800,000. The contractor bills 70%. The inspector saw 55%. Retainage 10%.

```
billed    = 800,000 x 70% = 560,000
supported = 800,000 x 55% = 440,000
gross cut = 120,000
net cut   = 120,000 x 90% = 108,000
```

Separately, the site work line is 900,000 and fully billed, while the signed site work subcontract is 650,000.

**Answer:** cut the payment by 108,000 until the two walk the job together. Ask for support for the 250,000 difference on site work. It may cover several subs or the contractor's own work. If it has no support, later lines may be short by up to 250,000. A difference alone does not prove front-loading.

## Case 9. A missing waiver and a recorded lien (P11, P12, H13, H14)

Hazel Point. This draw is 410,000 net. The framing sub's unconditional waiver for last month's 85,000 is missing. The title update shows a supplier's lien for 42,000, filed after the last draw.

**What is known:** the math supports 410,000. Payment of last month's 85,000 is not proven. A 42,000 claim is of record.

**What to do**
1. Do not treat the draw as ready to fund. Read what the loan agreement says about liens.
2. Ask for proof of the 85,000 payment and the waiver, and for the supplier's account and the contractor's position.
3. Take the lien to the title company and an attorney. Common cures are a recorded release, a bond, or title coverage the lender accepts. State law sets what works.
4. Whether to fund a reduced draw is the lender's decision. The two items total 127,000, but holding that amount is not automatically enough. A lender may require more, and may not be free to fund at all.

On a HUD-insured loan the title policy must show no such liens, so a holdback alone does not clear the item unless HUD and the lender accept it.

**Answer:** 410,000 is supported by the arithmetic and is not cleared for payment.

## Case 10. HUD's two interest tests (H8)

Ironwood Place, HUD-insured. Interest allocation 1,200,000, spent 744,000. Progress is 50%.

**Test 1, spending against progress**

```
spent = 744,000 / 1,200,000 = 62%
as percentage points: 62 - 50 = 12     (10 or more: yes)
as a ratio:           62 / 50 = 1.24   (1.10 or more: yes)
```

**Test 2, enough to reach final endorsement.** Forecast average balance 14,500,000, rate 6.00%, 210 days.

```
needed = 14,500,000 x 0.06 x 210 / 360 = 507,500
left   = 1,200,000 - 744,000           = 456,000
short  = 51,500
```

**Answer:** overspent on both tests. The lender must notify HUD immediately. If spending were 56%, the points reading (6) would pass and the ratio reading (1.12) would not. The guide does not settle which is right, so show both and ask HUD.

## Case 11. HOME pays a share of a draw with retainage (M1, M2)

Juniper Walk. HOME pays 25% of construction cost through a local agency. This draw is 800,000 gross with 10% retainage.

```
retainage       = 800,000 x 10% =  80,000
paid now        = 720,000
HOME share now  = 720,000 x 25% = 180,000
HOME share held =  80,000 x 25% =  20,000
```

**Answer:** request 180,000, not 200,000. Ask for the 20,000 when the retainage is paid. The agency must spend what it draws from the Treasury within 15 days, so the owner's paperwork should be complete before the agency draws. If the agency's agreement treats retainage differently, follow the agency.

## Case 12. HUD final retainage release (H3)

Kousa Gardens, HUD-insured, contractor unrelated to the owner. Contract 11,800,000. Retainage held 2.5% = 295,000. HUD's estimate for delayed landscaping is 64,000. A contested sub claim is 22,000. Liquidated damages computed at cost certification are 30,000, and actual damages are 18,500. All change orders together net to −7,000.

```
delayed items   = 64,000 x 150%               =  96,000
contested claim                               =  22,000
damages         = lesser of 30,000 and 18,500 =  18,500
net change orders, negative                   =   7,000
keep back                                     = 143,500
may be released = 295,000 - 143,500           = 151,500
```

**Answer:** up to 151,500, if every other condition in MAP Guide 12.15.5.D is met and HUD approves. The arithmetic does not replace those approvals.

## Case 13. "We're 55% billed with 45% of the loan left. Are we fine?" (P7, P8, P9)

**Answer: not enough information.** The two percentages have different bases. One is a share of the construction contract, and the other is a share of the loan.

The same facts fit both outcomes. Take a 10,000,000 contract that is 55% billed with 10% retainage, and a 12,000,000 loan with 5,400,000 left.

```
cash left on contract = 10,000,000 - (5,500,000 x 90%) = 5,050,000
```

| | Job A | Job B |
|---|---|---|
| Contract cash left | 5,050,000 | 5,050,000 |
| Soft costs and interest left | 600,000 | 1,300,000 |
| Loan left | 5,400,000 | 5,400,000 |
| Equity still to come in time | 700,000 | 0 |
| **Surplus or gap** | **450,000** | **−950,000** |

**Ask for:** forecast cost by line, paid to date, pending changes, unsigned work, interest rate and forecast finish, equity dates, and the inspector's percent complete. "55% billed" says nothing about how much is built.

## Case 14. "Retainage goes to 5% now. How much do we release?" (P4, H2)

Larch House. Gross to date 6,000,000. Retainage held 600,000. An email says "retainage goes to 5% at halfway."

**Answer: not enough information.** The release could be 300,000 or nothing.

```
reset:         600,000 - (6,000,000 x 5%) = 300,000 released
going forward: 0 released; 5% held on new work only
```

An email may not change a contract or a loan agreement. The lender may still be holding 10%, which would leave the owner to fund the release.

**Ask for:** the contract's retainage clause and any signed amendment, the loan agreement's clause, lender consent, surety consent if bonded, and the state's rule. On a HUD-insured loan, also ask for the rider and HUD's approval. Release nothing extra until those are in hand.
