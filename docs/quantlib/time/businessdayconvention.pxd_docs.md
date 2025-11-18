# Documentation: businessdayconvention.pxd

## File Metadata

- **Path:** `quantlib/time/businessdayconvention.pxd`
- **Size:** 277 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```cython
cdef extern from "ql/time/businessdayconvention.hpp" namespace "QuantLib" nogil:
    cpdef enum BusinessDayConvention:
        Following
        ModifiedFollowing
        Preceding
        ModifiedPreceding
        Unadjusted
        HalfMonthModifiedFollowing
        Nearest

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `businessdayconvention.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
