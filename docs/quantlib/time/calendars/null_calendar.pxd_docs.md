# Documentation: null_calendar.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/null_calendar.pxd`
- **Size:** 90 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from quantlib.time.calendar cimport Calendar

cdef class NullCalendar(Calendar):
    pass

```

## Detailed Analysis

### Classes Defined

- `NullCalendar`

## Keywords Extracted

2 keywords identified (see `null_calendar.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time.calendar`

---
*Generated: 2025-11-18 08:04:21*
