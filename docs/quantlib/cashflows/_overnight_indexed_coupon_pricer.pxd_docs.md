# Documentation: _overnight_indexed_coupon_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_overnight_indexed_coupon_pricer.pxd`
- **Size:** 660 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 14

## Source Code

```cython
from quantlib.types cimport Rate, Real
from libcpp cimport bool
from ._coupon_pricer cimport FloatingRateCouponPricer

cdef extern from 'ql/cashflows/overnightindexedcouponpricer.hpp' namespace 'QuantLib' nogil:
    cdef cppclass CompoundingOvernightIndexedCouponPricer(FloatingRateCouponPricer):
        pass
    cdef cppclass ArithmeticAveragedOvernightIndexedCouponPricer(FloatingRateCouponPricer):
        ArithmeticAveragedOvernightIndexedCouponPricer(
            Real meanReversion, # = 0.03
            Real volatility, # = 0.00 No convexity adjustment by default
            bool byApprox # = false, True to use Katsumi Takada approximation
        )

```

## Detailed Analysis

### Classes Defined

- `CompoundingOvernightIndexedCouponPricer`
- `ArithmeticAveragedOvernightIndexedCouponPricer`

## Keywords Extracted

4 keywords identified (see `_overnight_indexed_coupon_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._coupon_pricer`
- `FloatingRateCouponPricer`
- `Rate`
- `bool`
- `libcpp`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
