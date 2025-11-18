# Documentation: calendar.pxd

## File Metadata

- **Path:** `quantlib/time/calendar.pxd`
- **Size:** 119 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 7

## Source Code

```cython
from . cimport _calendar

from libcpp.vector cimport vector

cdef class Calendar:
    cdef _calendar.Calendar _thisptr

```

## Detailed Analysis

### Classes Defined

- `Calendar`

## Keywords Extracted

3 keywords identified (see `calendar.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_calendar`
- `libcpp.vector`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
