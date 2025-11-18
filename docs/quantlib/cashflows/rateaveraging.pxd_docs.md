# Documentation: rateaveraging.pxd

## File Metadata

- **Path:** `quantlib/cashflows/rateaveraging.pxd`
- **Size:** 189 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 5

## Source Code

```cython
cdef extern from 'ql/cashflows/rateaveraging.hpp' namespace 'QuantLib::RateAveraging':
    cpdef enum RateAveraging "QuantLib::RateAveraging::Type":
            Simple
            Compound

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `rateaveraging.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
