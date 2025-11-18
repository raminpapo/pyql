# Documentation: inflation_helpers.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/inflation_helpers.pxd`
- **Size:** 351 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 10

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from quantlib.termstructures.inflation.inflation_traits cimport (
    ZeroInflationTraits, YoYInflationTraits )

cdef class ZeroCouponInflationSwapHelper:
    cdef shared_ptr[ZeroInflationTraits.helper] _thisptr

cdef class YearOnYearInflationSwapHelper:
    cdef shared_ptr[YoYInflationTraits.helper] _thisptr

```

## Detailed Analysis

### Classes Defined

- `ZeroCouponInflationSwapHelper`
- `YearOnYearInflationSwapHelper`

## Keywords Extracted

4 keywords identified (see `inflation_helpers.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.handle`
- `quantlib.termstructures.inflation.inflation_traits`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
