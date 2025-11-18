# Documentation: coupon_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/coupon_pricer.pxd`
- **Size:** 303 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 4
- Lines of code: 12

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from . cimport _coupon_pricer as _cp

cdef class FloatingRateCouponPricer:
    cdef shared_ptr[_cp.FloatingRateCouponPricer] _thisptr

cdef class IborCouponPricer(FloatingRateCouponPricer):
    pass

cdef class CmsCouponPricer(FloatingRateCouponPricer):
    pass

```

## Detailed Analysis

### Classes Defined

- `FloatingRateCouponPricer`
- `IborCouponPricer`
- `CmsCouponPricer`

## Keywords Extracted

5 keywords identified (see `coupon_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_coupon_pricer`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
