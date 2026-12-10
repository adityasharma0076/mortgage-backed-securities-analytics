# Mortgage-backed securities analytics

Educational portfolio adaptation of Aditya Sharma's FIN611 Fixed Income Securities coursework, with AI-assisted reconstruction and validation. Hypothetical pool; currency unspecified in original workbook. No live market data.

![Risk dashboard](MBS_Risk_Dashboard.png)

## Project files
- [Excel model](MBS_Quantitative_Model.xlsx)
- [Research report](MBS_Research_Report.pdf)
- [Python model](mbs_model.py) and [tests](test_mbs_model.py)
- [Scenario results](scenario_results.csv)
- [Validation and limitations](MODEL_VALIDATION.md)

## Results
| Scenario | PSA | Rate shock | PV ($m) | WAL (years) |
|---|---:|---:|---:|---:|
| Base | 150% | +0 bp | 330.32 | 9.37 |
| Down | 200% | -50 bp | 336.14 | 7.79 |
| Up | 120% | +50 bp | 321.41 | 10.62 |

Scenario effective duration: 4.46 years; scenario convexity: -374.42 years squared. These combine rate and prepayment changes, not pure rate derivatives.

## Method
Monthly surviving-pool amortization, PSA CPR ramp, SMM conversion, 6.5% investor interest, sequential principal waterfall A/B/C/D ($175m/$75m/$30m/$20m), and IO/PO decomposition. A flat 5% continuously compounded illustrative discount rate replaces the unvalidated original curve.

## Reproduce
Run `python mbs_model.py` and `python -m unittest -v` with Python 3. No external dependencies.

Review coursework publication permissions before making public.
