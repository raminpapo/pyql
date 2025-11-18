# Documentation: cms_coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/cms_coupon.pxd`
- **Size:** 106 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from .floating_rate_coupon cimport FloatingRateCoupon

cdef class CmsCoupon(FloatingRateCoupon):
    pass

```

## Detailed Analysis

### Classes Defined

- `CmsCoupon`

## Keywords Extracted

2 keywords identified (see `cms_coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.floating_rate_coupon`
- `FloatingRateCoupon`

---
*Generated: 2025-11-18 08:04:21*
