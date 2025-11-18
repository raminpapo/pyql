# Documentation: cap_floored_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/cap_floored_coupon.pxd`
- **Size:** 338 bytes (12 lines)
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
from .floating_rate_coupon cimport FloatingRateCoupon
from . cimport _cap_floored_coupon as _cfc

cdef class CappedFlooredCoupon(FloatingRateCoupon):
    cdef inline _cfc.CappedFlooredCoupon* as_ptr(self)

cdef class CappedFlooredIborCoupon(CappedFlooredCoupon):
    pass

cdef class CappedFlooredCmsCoupon(CappedFlooredCoupon):
    pass

```

## Detailed Analysis

### Classes Defined

- `CappedFlooredCoupon`
- `CappedFlooredIborCoupon`
- `CappedFlooredCmsCoupon`

## Keywords Extracted

5 keywords identified (see `cap_floored_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.floating_rate_coupon`
- `FloatingRateCoupon`
- `_cap_floored_coupon`

---
*Generated: 2025-11-18 08:04:21*
