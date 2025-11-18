# Documentation: README

## File Metadata

- **Path:** `examples/README`
- **Size:** 881 bytes (28 lines)
- **Language:** text
- **Extension:** ``

## Overview

This is a text source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 28

## Source Code

```text
QuantLib / Cython example: Construction of zero-coupon curves from FRB data

1) Download swap and deposit rate data from the Federal Reserve database:
www.federalreserve.gov/datadownload

2) Read the csv file and build a time series of deposit and swap rates

3) Use QuantLib to compute a zero-coupon curve for a given date

Calibration of Heston model on SPX option data
==============================================

1) process_SPX_options.py computes:
    - market implied forward, interest rate and dividend yield
    - implied market volatility (bid/ask)
    - quick delta
    - filters quotes to retain only the quotes with a QD between .2 and .8
    
2) calibrate_heston estimate the parameters by non-linear least-square 
    error computed on difference between market vol and model vol
    
3) calibration_plot displays fitted and market vols at selected expiries.






```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `README_kw.md`)

## Related Files

**Imported modules:**

- `FRB`
- `the`

---
*Generated: 2025-11-18 08:04:21*
