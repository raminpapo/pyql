# Documentation: _null_calendar.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_null_calendar.pxd`
- **Size:** 189 bytes (7 lines)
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
from quantlib.time._calendar cimport Calendar

cdef extern from 'ql/time/calendars/nullcalendar.hpp' namespace 'QuantLib':
    cdef cppclass NullCalendar(Calendar):
        NullCalendar()


```

## Detailed Analysis

### Classes Defined

- `NullCalendar`

## Keywords Extracted

3 keywords identified (see `_null_calendar.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
