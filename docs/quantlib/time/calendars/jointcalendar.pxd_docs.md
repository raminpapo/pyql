# Documentation: jointcalendar.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/jointcalendar.pxd`
- **Size:** 513 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 14

## Source Code

```cython
from quantlib.time.calendar cimport Calendar

cdef extern from 'ql/time/calendars/jointcalendar.hpp' namespace 'QuantLib' nogil:

    cpdef enum JointCalendarRule:
        JoinHolidays    # A date is a holiday for the joint calendar
                        # if it is a holiday for any of the given calendars
        JoinBusinessDays # A date is a business day for the joint calendar
                         # if it is a business day for any of the given calendars

cdef class JointCalendar(Calendar):
    pass


```

## Detailed Analysis

### Classes Defined

- `JointCalendar`

## Keywords Extracted

4 keywords identified (see `jointcalendar.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time.calendar`

---
*Generated: 2025-11-18 08:04:21*
