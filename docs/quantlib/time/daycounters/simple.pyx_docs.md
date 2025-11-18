# Documentation: simple.pyx

## File Metadata

- **Path:** `quantlib/time/daycounters/simple.pyx`
- **Size:** 968 bytes (38 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""This module contains "simple" Daycounter classes, i.e. which do not depend on
a convention"""

**Code Statistics:**
- Classes: 5
- Functions/Methods: 10
- Lines of code: 38

## Source Code

```cython
"""This module contains "simple" Daycounter classes, i.e. which do not depend on
a convention"""

from . cimport _simple
from quantlib.time.daycounter cimport DayCounter
from quantlib.time.calendars.target cimport TARGET
from quantlib.time.calendar cimport Calendar
from libcpp cimport bool

cdef class Actual365Fixed(DayCounter):

    def __cinit__(self):
        self._thisptr = new _simple.Actual365Fixed()


cdef class Actual360(DayCounter):

    def __cinit__(self, bool include_last_day = False):
        self._thisptr = new _simple.Actual360(include_last_day)


cdef class Business252(DayCounter):

    def __cinit__(self, Calendar calendar=TARGET()):
        self._thisptr = new _simple.Business252(calendar._thisptr)


cdef class OneDayCounter(DayCounter):

    def __cinit__(self):
        self._thisptr = new _simple.OneDayCounter()


cdef class SimpleDayCounter(DayCounter):

    def __cinit__(self):
        self._thisptr = new _simple.SimpleDayCounter()

```

## Detailed Analysis

### Classes Defined

- `Actual365Fixed`
- `Actual360`
- `Business252`
- `OneDayCounter`
- `SimpleDayCounter`

### Functions/Methods

- `__cinit__()`
- `__cinit__()`
- `__cinit__()`
- `__cinit__()`
- `__cinit__()`

## Keywords Extracted

8 keywords identified (see `simple.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Calendar`
- `DayCounter`
- `TARGET`
- `_simple`
- `bool`
- `libcpp`
- `quantlib.time.calendar`
- `quantlib.time.calendars.target`
- `quantlib.time.daycounter`

---
*Generated: 2025-11-18 08:04:21*
