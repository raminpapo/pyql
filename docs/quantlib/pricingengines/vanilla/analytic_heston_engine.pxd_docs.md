# Documentation: analytic_heston_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/analytic_heston_engine.pxd`
- **Size:** 1,116 bytes (26 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 5
- Lines of code: 26

## Source Code

```cython
from quantlib.pricingengines.engine cimport PricingEngine
from ._analytic_heston_engine cimport AnalyticHestonEngine as AHE

cdef class AnalyticHestonEngine(PricingEngine):
    pass

cdef class Integration:
    cdef AHE.Integration* itg

cdef extern from "ql/pricingengines/vanilla/analytichestonengine.hpp" \
    namespace "QuantLib::AnalyticHestonEngine":
     cpdef enum ComplexLogFormula:
         # Gatheral form of characteristic function w/o control variate
         Gatheral,
         # old branch correction form of the characteristic function w/o control variate
         BranchCorrection,
         # Gatheral form with Andersen-Piterbarg control variate
         AndersenPiterbarg,
         # same as AndersenPiterbarg, but a slightly better control variate
         AndersenPiterbargOptCV
         # Gatheral form with asymptotic expansion of the characteristic function as control variate
         # https://hpcquantlib.wordpress.com/2020/08/30/a-novel-control-variate-for-the-heston-model
         AsymptoticChF
         # auto selection of best control variate algorithm from above
         OptimalCV

```

## Detailed Analysis

### Classes Defined

- `AnalyticHestonEngine`
- `Integration`

## Keywords Extracted

6 keywords identified (see `analytic_heston_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._analytic_heston_engine`
- `AnalyticHestonEngine`
- `PricingEngine`
- `above`
- `quantlib.pricingengines.engine`

---
*Generated: 2025-11-18 08:04:21*
