# Documentation: null_calendar.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/null_calendar.pyx`
- **Size:** 341 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    '''Calendar for reproducing theoretical calculations.

    This calendar has no holidays. It ensures that dates at whole-month
    distances have the same day of month.

    '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 13

## Source Code

```cython
cimport quantlib.time.calendars._null_calendar as _nc

cdef class NullCalendar(Calendar):
    '''Calendar for reproducing theoretical calculations.

    This calendar has no holidays. It ensures that dates at whole-month
    distances have the same day of month.

    '''

    def __cinit__(self):
        self._thisptr = _nc.NullCalendar()

```

## Detailed Analysis

### Classes Defined

- `NullCalendar`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `null_calendar.pyx_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.time.calendars._null_calendar`

---
*Generated: 2025-11-18 08:04:21*
