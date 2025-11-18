# Documentation: conundrum_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/conundrum_pricer.pxd`
- **Size:** 154 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from .coupon_pricer cimport CmsCouponPricer

cdef class HaganPricer(CmsCouponPricer):
    pass

cdef class AnalyticHaganPricer(CmsCouponPricer):
    pass

```

## Detailed Analysis

### Classes Defined

- `HaganPricer`
- `AnalyticHaganPricer`

## Keywords Extracted

3 keywords identified (see `conundrum_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.coupon_pricer`
- `CmsCouponPricer`

---
*Generated: 2025-11-18 08:04:21*
