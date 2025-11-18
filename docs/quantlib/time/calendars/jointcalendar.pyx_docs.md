# Documentation: jointcalendar.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/jointcalendar.pyx`
- **Size:** 750 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    '''
    Joint calendar
    Depending on the chosen rule, this calendar has a set of
    business days given by either the union or the intersection
    of the sets of business days of the given calendars.
    '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 20

## Source Code

```cython
from cython.operator cimport dereference as deref
cimport cython
cimport quantlib.time.calendars._jointcalendar as _jc
cimport quantlib.time._calendar as _cal
from quantlib.time.calendar cimport Calendar

cdef class JointCalendar(Calendar):
    '''
    Joint calendar
    Depending on the chosen rule, this calendar has a set of
    business days given by either the union or the intersection
    of the sets of business days of the given calendars.
    '''

    @cython.cpp_locals(True)
    def __cinit__(self, Calendar c1, Calendar c2, JointCalendarRule jc = JointCalendarRule.JoinHolidays):
        self._thisptr = _jc.JointCalendar(c1._thisptr,
                                          c2._thisptr,
                                          jc)

```

## Detailed Analysis

### Classes Defined

- `JointCalendar`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `jointcalendar.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `cython`
- `cython.operator`
- `dereference`
- `quantlib.time._calendar`
- `quantlib.time.calendar`
- `quantlib.time.calendars._jointcalendar`

---
*Generated: 2025-11-18 08:04:21*
