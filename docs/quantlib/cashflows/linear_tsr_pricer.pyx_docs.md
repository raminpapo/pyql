# Documentation: linear_tsr_pricer.pyx

## File Metadata

- **Path:** `quantlib/cashflows/linear_tsr_pricer.pyx`
- **Size:** 1,909 bytes (48 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 7
- Lines of code: 48

## Source Code

```cython
include '../types.pxi'

from . cimport _coupon_pricer as _cp
cimport quantlib.termstructures.volatility.swaption._swaption_vol_structure as _svs
from quantlib.termstructures.volatility.swaption.swaption_vol_structure \
    cimport SwaptionVolatilityStructure
from quantlib.handle cimport Handle, shared_ptr, static_pointer_cast
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.quote cimport Quote

cdef class LinearTsrPricer(CmsCouponPricer):
    def __init__(self, swaption_vol not None,
                 Quote mean_reversion not None,
                 HandleYieldTermStructure coupon_discount_curve=HandleYieldTermStructure(),
                 Settings settings=Settings()):

        self._thisptr = shared_ptr[_cp.FloatingRateCouponPricer](
                new QlLinearTsrPricer(
            SwaptionVolatilityStructure.swaption_vol_handle(swaption_vol),
            mean_reversion.handle(),
            coupon_discount_curve.handle,
            settings._thisptr
        ))

cdef class Settings:
    def with_rate_bound(self, Real lower_rate_bound=0.0001,
            Real upper_rate_bound=2.0000):
        self._thisptr.withRateBound(lower_rate_bound,
                upper_rate_bound)
        return self

    def with_vega_ratio(self, Real vega_ratio=0.01,
            lower_rate_bound=None, upper_rate_bound=None):
        if lower_rate_bound is not None and upper_rate_bound is not None:
            self._thisptr.withVegaRatio(vega_ratio, <Real?>lower_rate_bound,
                    <Real?>upper_rate_bound)
        else:
            self._thisptr.withVegaRatio(vega_ratio)
        return self

    def with_price_threshold(self, Real price_threshold=1e-8):
        self._thisptr.withPriceThreshold(price_threshold)
        return self

    def with_bs_std_devs(self, Real std_devs):
        self._thisptr.withBSStdDevs(std_devs)
        return self

```

## Detailed Analysis

### Classes Defined

- `LinearTsrPricer`
- `Settings`

### Functions/Methods

- `__init__()`
- `with_rate_bound()`
- `with_vega_ratio()`
- `with_price_threshold()`
- `with_bs_std_devs()`

## Keywords Extracted

8 keywords identified (see `linear_tsr_pricer.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `HandleYieldTermStructure`
- `Quote`
- `SwaptionVolatilityStructure`
- `_coupon_pricer`
- `quantlib.handle`
- `quantlib.quote`
- `quantlib.termstructures.volatility.swaption._swaption_vol_structure`
- `quantlib.termstructures.volatility.swaption.swaption_vol_structure`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
