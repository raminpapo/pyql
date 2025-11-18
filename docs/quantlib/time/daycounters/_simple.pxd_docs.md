# Documentation: _simple.pxd

## File Metadata

- **Path:** `quantlib/time/daycounters/_simple.pxd`
- **Size:** 868 bytes (31 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 5
- Functions/Methods: 10
- Lines of code: 31

## Source Code

```cython
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar
from libcpp cimport bool

cdef extern from 'ql/time/daycounters/actual365fixed.hpp' namespace 'QuantLib':

    cdef cppclass Actual365Fixed(DayCounter):
        pass

cdef extern from 'ql/time/daycounters/actual360.hpp' namespace 'QuantLib':

    cdef cppclass Actual360(DayCounter):
        Actual360()
        Actual360(bool includeLastDay)

cdef extern from 'ql/time/daycounters/business252.hpp' namespace 'QuantLib':

    cdef cppclass Business252(DayCounter):
        Business252(Calendar c)


cdef extern from 'ql/time/daycounters/one.hpp' namespace 'QuantLib':

    cdef cppclass OneDayCounter(DayCounter):
        pass

cdef extern from 'ql/time/daycounters/simpledaycounter.hpp' namespace 'QuantLib':

    cdef cppclass SimpleDayCounter(DayCounter):
        pass

```

## Detailed Analysis

### Classes Defined

- `Actual365Fixed`
- `Actual360`
- `Business252`
- `OneDayCounter`
- `SimpleDayCounter`

## Keywords Extracted

7 keywords identified (see `_simple.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `DayCounter`
- `bool`
- `libcpp`
- `quantlib.time._calendar`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
