# Documentation: linear_tsr_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/linear_tsr_pricer.pxd`
- **Size:** 236 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 9

## Source Code

```cython
from .coupon_pricer cimport CmsCouponPricer
from ._linear_tsr_pricer cimport LinearTsrPricer as QlLinearTsrPricer

cdef class Settings:
    cdef QlLinearTsrPricer.Settings _thisptr

cdef class LinearTsrPricer(CmsCouponPricer):
    pass

```

## Detailed Analysis

### Classes Defined

- `Settings`
- `LinearTsrPricer`

## Keywords Extracted

4 keywords identified (see `linear_tsr_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._linear_tsr_pricer`
- `.coupon_pricer`
- `CmsCouponPricer`
- `LinearTsrPricer`

---
*Generated: 2025-11-18 08:04:21*
