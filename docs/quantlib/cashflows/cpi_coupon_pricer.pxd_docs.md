# Documentation: cpi_coupon_pricer.pxd

## File Metadata

- **Path:** `quantlib/cashflows/cpi_coupon_pricer.pxd`
- **Size:** 163 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 6

## Source Code

```cython
from . cimport _cpi_coupon_pricer as _cpi
from .inflation_coupon_pricer cimport InflationCouponPricer

cdef class CPICouponPricer(InflationCouponPricer):
    pass

```

## Detailed Analysis

### Classes Defined

- `CPICouponPricer`

## Keywords Extracted

2 keywords identified (see `cpi_coupon_pricer.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.inflation_coupon_pricer`
- `InflationCouponPricer`
- `_cpi_coupon_pricer`

---
*Generated: 2025-11-18 08:04:21*
