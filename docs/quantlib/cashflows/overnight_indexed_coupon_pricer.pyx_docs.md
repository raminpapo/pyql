# Documentation: overnight_indexed_coupon_pricer.pyx

## File Metadata

- **Path:** `quantlib/cashflows/overnight_indexed_coupon_pricer.pyx`
- **Size:** 839 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

        """ pricer for arithmetically averaged overnight indexed coupons

        Reference: Katsumi Takada 2011, Valuation of Arithmetically Average of
        Fed Funds Rates and Construction of the US Dollar Swap Yield Curve"""

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 17

## Source Code

```cython
from quantlib.types cimport Real
from libcpp cimport bool
from . cimport _overnight_indexed_coupon_pricer as _oicp

cdef class CompoundingOvernightIndexedCouponPricer(FloatingRateCouponPricer):
     def __init__(self):
         self._thisptr.reset(new _oicp.CompoundingOvernightIndexedCouponPricer())

cdef class ArithmeticAveragedOvernightIndexedCouponPricer(FloatingRateCouponPricer):
    def __init__(self, Real mean_reversion = 0.03, Real volatility=0.0, bool by_approx=False):
        """ pricer for arithmetically averaged overnight indexed coupons

        Reference: Katsumi Takada 2011, Valuation of Arithmetically Average of
        Fed Funds Rates and Construction of the US Dollar Swap Yield Curve"""

        self._thisptr.reset(new _oicp.ArithmeticAveragedOvernightIndexedCouponPricer(mean_reversion, volatility, by_approx))

```

## Detailed Analysis

### Classes Defined

- `CompoundingOvernightIndexedCouponPricer`
- `ArithmeticAveragedOvernightIndexedCouponPricer`

### Functions/Methods

- `__init__()`
- `__init__()`

## Keywords Extracted

4 keywords identified (see `overnight_indexed_coupon_pricer.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Real`
- `_overnight_indexed_coupon_pricer`
- `bool`
- `libcpp`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
