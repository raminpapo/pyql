# Documentation: volatilitytype.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/volatilitytype.pxd`
- **Size:** 160 bytes (5 lines)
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
cdef extern from 'ql/termstructures/volatility/volatilitytype.hpp' namespace 'QuantLib':
    cpdef enum VolatilityType:
        ShiftedLognormal
        Normal

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `volatilitytype.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
