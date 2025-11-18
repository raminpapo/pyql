# Documentation: daycounter.pxd

## File Metadata

- **Path:** `quantlib/time/daycounter.pxd`
- **Size:** 94 bytes (6 lines)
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
from . cimport _daycounter

cdef class DayCounter:

    cdef _daycounter.DayCounter* _thisptr

```

## Detailed Analysis

### Classes Defined

- `DayCounter`

## Keywords Extracted

3 keywords identified (see `daycounter.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_daycounter`

---
*Generated: 2025-11-18 08:04:21*
