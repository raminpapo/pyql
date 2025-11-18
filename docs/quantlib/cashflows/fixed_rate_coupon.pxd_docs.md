# Documentation: fixed_rate_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/fixed_rate_coupon.pxd`
- **Size:** 244 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 10

## Source Code

```cython
from quantlib.cashflows.coupon cimport Coupon
from quantlib.cashflow cimport Leg
cimport quantlib.cashflows._fixed_rate_coupon as _frc

cdef class FixedRateCoupon(Coupon):
    pass

cdef class FixedRateLeg(Leg):
    cdef _frc.FixedRateLeg* frl

```

## Detailed Analysis

### Classes Defined

- `FixedRateCoupon`
- `FixedRateLeg`

## Keywords Extracted

4 keywords identified (see `fixed_rate_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Coupon`
- `Leg`
- `quantlib.cashflow`
- `quantlib.cashflows._fixed_rate_coupon`
- `quantlib.cashflows.coupon`

---
*Generated: 2025-11-18 08:04:21*
