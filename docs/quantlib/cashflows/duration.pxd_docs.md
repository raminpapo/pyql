# Documentation: duration.pxd

## File Metadata

- **Path:** `quantlib/cashflows/duration.pxd`
- **Size:** 184 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
cdef extern from "ql/cashflows/duration.hpp" namespace "QuantLib::Duration" nogil:
    cpdef enum Duration "QuantLib::Duration::Type":
        Simple
        Macaulay
        Modified

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `duration.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
