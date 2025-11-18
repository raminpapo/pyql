# Documentation: coupon.pxd

## File Metadata

- **Path:** `quantlib/cashflows/coupon.pxd`
- **Size:** 166 bytes (6 lines)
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
from quantlib.cashflow cimport CashFlow
cimport quantlib.cashflows._coupon as _coupon

cdef class Coupon(CashFlow):
    cdef inline _coupon.Coupon* _get_coupon(self)

```

## Detailed Analysis

### Classes Defined

- `Coupon`

## Keywords Extracted

3 keywords identified (see `coupon.pxd_kw.md`)

## Related Files

**Imported modules:**

- `CashFlow`
- `quantlib.cashflow`
- `quantlib.cashflows._coupon`

---
*Generated: 2025-11-18 08:04:21*
