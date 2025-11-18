# Documentation: conundrum_pricer.pyx

## File Metadata

- **Path:** `quantlib/cashflows/conundrum_pricer.pyx`
- **Size:** 1,653 bytes (43 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 5
- Lines of code: 43

## Source Code

```cython
include '../types.pxi'

from . cimport _conundrum_pricer as _conp
from . cimport _coupon_pricer as _cp
cimport quantlib.termstructures.volatility.swaption._swaption_vol_structure as _svs
from quantlib.termstructures.volatility.swaption.swaption_vol_structure \
    cimport SwaptionVolatilityStructure
from quantlib.handle cimport Handle, shared_ptr, static_pointer_cast
from quantlib.quote cimport Quote

cpdef enum YieldCurveModel:
    Standard = _conp.Standard
    ExactYield = _conp.ExactYield
    ParallelShifts = _conp.ParallelShifts
    NonParallelShifts = _conp.NonParallelShifts


cdef class NumericHaganPricer(CmsCouponPricer):
    def __init__(self, swaption_vol not None,
                 YieldCurveModel yieldcurve_model,
                 Quote mean_reversion not None,
                 Rate lower_limit=0.,
                 Rate upper_limit=1.,
                 Real precision=1e-6):

        self._thisptr = shared_ptr[_cp.FloatingRateCouponPricer](new _conp.NumericHaganPricer(
            SwaptionVolatilityStructure.swaption_vol_handle(swaption_vol),
            yieldcurve_model,
            mean_reversion.handle(),
            lower_limit,
            upper_limit,
            precision
        ))

cdef class AnalyticHaganPricer(CmsCouponPricer):
    def __init__(self, swaption_vol not None,
                 YieldCurveModel yieldcurve_model,
                 Quote mean_reversion not None):
        self._thisptr = shared_ptr[_cp.FloatingRateCouponPricer](new _conp.AnalyticHaganPricer(
            SwaptionVolatilityStructure.swaption_vol_handle(swaption_vol),
            yieldcurve_model,
            mean_reversion.handle()))

```

## Detailed Analysis

### Classes Defined

- `NumericHaganPricer`
- `AnalyticHaganPricer`

### Functions/Methods

- `__init__()`
- `__init__()`

## Keywords Extracted

5 keywords identified (see `conundrum_pricer.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `Quote`
- `SwaptionVolatilityStructure`
- `_conundrum_pricer`
- `_coupon_pricer`
- `quantlib.handle`
- `quantlib.quote`
- `quantlib.termstructures.volatility.swaption._swaption_vol_structure`
- `quantlib.termstructures.volatility.swaption.swaption_vol_structure`

---
*Generated: 2025-11-18 08:04:21*
