# Documentation: _conundrum_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_conundrum_pricer.pxd`
- **Size:** 1,231 bytes (33 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 6
- Lines of code: 33

## Source Code

```cython
include '../types.pxi'
from quantlib.handle cimport Handle
from quantlib._quote cimport Quote
from ._coupon_pricer cimport CmsCouponPricer
from quantlib.termstructures.volatility.swaption._swaption_vol_structure \
    cimport SwaptionVolatilityStructure

cdef extern from 'ql/cashflows/conundrumpricer.hpp' namespace 'QuantLib::GFunctionFactory':
    cdef enum YieldCurveModel:
        Standard
        ExactYield
        ParallelShifts
        NonParallelShifts

cdef extern from 'ql/cashflows/conundrumpricer.hpp' namespace 'QuantLib':
    cdef cppclass HaganPricer(CmsCouponPricer):
        pass

    cdef cppclass NumericHaganPricer(CmsCouponPricer):
        NumericHaganPricer(
                const Handle[SwaptionVolatilityStructure]& swaptionVol,
                YieldCurveModel modelOfYieldCurve,
                const Handle[Quote]& meanReversion,
                Rate lowerLimit, # = 0.0,
                Rate upperLimit, # = 1.0,
                Real precision) # = 1.0e-6,

    cdef cppclass AnalyticHaganPricer(HaganPricer):
        AnalyticHaganPricer(
            const Handle[SwaptionVolatilityStructure]& swaptionVol,
            YieldCurveModel modelOfYieldCurve,
            const Handle[Quote]& meanReversion)

```

## Detailed Analysis

### Classes Defined

- `HaganPricer`
- `NumericHaganPricer`
- `AnalyticHaganPricer`

## Keywords Extracted

6 keywords identified (see `_conundrum_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._coupon_pricer`
- `CmsCouponPricer`
- `Handle`
- `Quote`
- `SwaptionVolatilityStructure`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.termstructures.volatility.swaption._swaption_vol_structure`

---
*Generated: 2025-11-18 08:04:21*
