# Documentation: overnight_indexed_coupon_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/overnight_indexed_coupon_pricer.pxd`
- **Size:** 238 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from .coupon_pricer cimport FloatingRateCouponPricer

cdef class CompoundingOvernightIndexedCouponPricer(FloatingRateCouponPricer):
     pass


cdef class ArithmeticAveragedOvernightIndexedCouponPricer(FloatingRateCouponPricer):
    pass

```

## Detailed Analysis

### Classes Defined

- `CompoundingOvernightIndexedCouponPricer`
- `ArithmeticAveragedOvernightIndexedCouponPricer`

## Keywords Extracted

3 keywords identified (see `overnight_indexed_coupon_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.coupon_pricer`
- `FloatingRateCouponPricer`

---
*Generated: 2025-11-18 08:04:21*
