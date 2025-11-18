# Documentation: floating_rate_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/floating_rate_coupon.pxd`
- **Size:** 187 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
from quantlib.cashflows.coupon cimport Coupon
from . cimport _floating_rate_coupon as _frc

cdef class FloatingRateCoupon(Coupon):
    cdef inline _frc.FloatingRateCoupon* _get_frc(self)

```

## Detailed Analysis

### Classes Defined

- `FloatingRateCoupon`

## Keywords Extracted

3 keywords identified (see `floating_rate_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Coupon`
- `_floating_rate_coupon`
- `quantlib.cashflows.coupon`

---
*Generated: 2025-11-18 08:04:21*
