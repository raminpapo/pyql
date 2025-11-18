# Documentation: rate_helpers.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/rate_helpers.pxd`
- **Size:** 202 bytes (9 lines)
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
from . cimport _rate_helpers as _rh
from quantlib.handle cimport shared_ptr

cdef class RateHelper:
    cdef shared_ptr[_rh.RateHelper] _thisptr

cdef class RelativeDateRateHelper(RateHelper):
    pass

```

## Detailed Analysis

### Classes Defined

- `RateHelper`
- `RelativeDateRateHelper`

## Keywords Extracted

4 keywords identified (see `rate_helpers.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_rate_helpers`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
