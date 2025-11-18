# Documentation: ibor_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/ibor_coupon.pxd`
- **Size:** 236 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 3
- Lines of code: 12

## Source Code

```cython
from quantlib.cashflows.floating_rate_coupon cimport FloatingRateCoupon
from quantlib.cashflow cimport Leg

cdef class IborCoupon(FloatingRateCoupon):
    pass

cdef class IborLeg(Leg):
    pass

cdef class IborCouponSettings:
    pass

```

## Detailed Analysis

### Classes Defined

- `IborCoupon`
- `IborLeg`
- `IborCouponSettings`

## Keywords Extracted

4 keywords identified (see `ibor_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `FloatingRateCoupon`
- `Leg`
- `quantlib.cashflow`
- `quantlib.cashflows.floating_rate_coupon`

---
*Generated: 2025-11-18 08:04:21*
