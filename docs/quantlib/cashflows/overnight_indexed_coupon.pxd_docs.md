# Documentation: overnight_indexed_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/overnight_indexed_coupon.pxd`
- **Size:** 266 bytes (10 lines)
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
from .floating_rate_coupon cimport FloatingRateCoupon
from quantlib.cashflow cimport Leg
from . cimport _overnight_indexed_coupon as _oic

cdef class OvernightIndexedCoupon(FloatingRateCoupon):
    pass

cdef class OvernightLeg(Leg):
    cdef _oic.OvernightLeg* leg

```

## Detailed Analysis

### Classes Defined

- `OvernightIndexedCoupon`
- `OvernightLeg`

## Keywords Extracted

4 keywords identified (see `overnight_indexed_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.floating_rate_coupon`
- `FloatingRateCoupon`
- `Leg`
- `_overnight_indexed_coupon`
- `quantlib.cashflow`

---
*Generated: 2025-11-18 08:04:21*
