# Can we reallocate the unused marketing budget?

**Hold the funds until Marketing confirms whether the campaign moved or was canceled.** January finished 6.5 ahead of plan across five lines. Hosting and support software ran 13.5 over budget between them. The entire favorable result depends on 20 of unspent marketing budget.

[Download the Excel model](forecast-review.xlsx?raw=true) · [Open Finance File Triage](https://bortlesboat.github.io/variance-memo/) and select **Load demo sample**.

## January 2026 review

The figures are synthetic and shown in thousands of units. Positive impacts improve the result. This is a five-line extract, so the subtotal covers only the revenue and costs shown.

| Source row | Account | Plan | Actual | Impact on result |
| ---: | --- | ---: | ---: | ---: |
| 2 | SaaS recurring revenue | 100 | 120 | +20 |
| 3 | Expansion revenue | 90 | 70 | −20 |
| 4 | Cloud hosting | 35 | 42.5 | −7.5 |
| 5 | Demand generation | 50 | 30 | +20 |
| 6 | Support software | 12 | 18 | −6 |
| | **Revenue less listed costs** | **93** | **99.5** | **+6.5** |

Total revenue hit plan at 190, but expansion missed by 22.2%. I’d ask Sales which deals slipped and which were lost before assuming that recurring revenue will keep covering the gap. Hosting absorbed 22.4% of revenue against 18.4% planned.

## What changes the February forecast?

I’d keep the existing February plan as the starting point and model only incremental changes. Assume revenue meets plan and all other lines stay on budget.

| What the owners confirm | February impact vs. plan | January and February combined vs. plan |
| --- | ---: | ---: |
| Campaign canceled, both cost overruns end | 0 | +6.5 |
| Campaign moves to February, both overruns end | −20 | −13.5 |
| Campaign moves to February, both overruns repeat | −33.5 | −27 |

Before the forecast goes out, I’d check three items.

- **Marketing and Accounting** — Check the purchase order and service date. If the work happened in January, review the accrual before treating it as February spend.
- **Engineering** — Compare usage and unit rates with the cloud bill. Carry forward only the portion that will repeat.
- **Support** — Match the software invoice to license counts and contract dates. Separate new seats from a one-time charge.

Even if the campaign was canceled, repeating both overruns would put the two months **7 behind plan**. I’d release funds only after confirming what the business can afford across both months.

The [sample data](https://github.com/Bortlesboat/Bortlesboat.github.io/blob/2e88b65d78e11b7c74780f5a2701288c5df8dfde/public/variance-memo/src/app.js#L3-L8) supplies January actuals and budgets. The February assumptions are illustrative. The workbook lets you change each percentage independently.
