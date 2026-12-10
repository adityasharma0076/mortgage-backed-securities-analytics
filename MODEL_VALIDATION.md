# Model validation

Original source: FIN611_Aditya_Sharma.xlsx, CH 8 Q2 BASE/DOWN/UP, Q3 BASE and Q6 BASE. Original workbook is unchanged.

Corrections: scenario PSA inputs replace hardcoded 150%; scheduled payments recast over remaining term for surviving homogeneous pool; investor coupon replaces gross mortgage interest; tranche principal allocated sequentially from remaining cash, capped by balances; IO/PO and tranche PV reconcile; duration and convexity use linked scenario PVs.

Validation performed: four Python unit tests passed, including five prepayment scenarios and monthly waterfall checks. Cached Excel scenario PV, WAL, IO/PO and all four tranche PVs agree with Python within $0.01 (WAL within 0.01 years). Principal and tranche PV residuals below $0.01; no cached Excel error cells.

Limitations: flat 5% continuous yield is an illustrative replacement, not a validated reconstruction of original Nelson-Siegel-Svensson curve. No default, delinquency, stochastic rates, OAS, servicing delays or calibrated prepayment response. Original PAC/support and other coursework (futures, repo, IRR) excluded. Tranche balances fixed to original $300m pool; maturity fixed at 360 rows. If editing assumptions, keep tranche notionals equal to pool principal and maturity at 360. Scenario shocks and PSA are independent editable inputs; risk metrics assume symmetric shocks equal to Inputs B11. Currency unspecified. Not investment advice or production model.
