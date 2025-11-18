# Documentation: inflation_coupon_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/inflation_coupon_pricer.pxd`
- **Size:** 250 bytes (9 lines)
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
from quantlib.handle cimport shared_ptr
from . cimport _inflation_coupon_pricer as _icp

cdef class InflationCouponPricer:
    cdef shared_ptr[_icp.InflationCouponPricer] _thisptr

cdef class YoYInflationCouponPricer(InflationCouponPricer):
    pass

```

## Detailed Analysis

### Classes Defined

- `InflationCouponPricer`
- `YoYInflationCouponPricer`

## Keywords Extracted

4 keywords identified (see `inflation_coupon_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_inflation_coupon_pricer`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
