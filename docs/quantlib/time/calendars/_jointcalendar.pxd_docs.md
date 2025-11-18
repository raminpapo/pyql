# Documentation: _jointcalendar.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_jointcalendar.pxd`
- **Size:** 390 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 11

## Source Code

```cython
from libcpp.string cimport string

from quantlib.time._calendar cimport Calendar
from .jointcalendar cimport JointCalendarRule

cdef extern from 'ql/time/calendars/jointcalendar.hpp' namespace 'QuantLib' nogil:
    cdef cppclass JointCalendar(Calendar):
            JointCalendar(Calendar& c1,
                          Calendar& c2,
                          JointCalendarRule r) except +

```

## Detailed Analysis

### Classes Defined

- `JointCalendar`

## Keywords Extracted

3 keywords identified (see `_jointcalendar.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.jointcalendar`
- `Calendar`
- `JointCalendarRule`
- `libcpp.string`
- `quantlib.time._calendar`
- `string`

---
*Generated: 2025-11-18 08:04:21*
