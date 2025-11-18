# Documentation: _termstructure.pxd

## File Metadata

- **Path:** `quantlib/_termstructure.pxd`
- **Size:** 543 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 17

## Source Code

```cython
from quantlib.types cimport Natural, Time
from quantlib.time._calendar cimport Calendar
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter

cdef extern from 'ql/termstructure.hpp' namespace 'QuantLib' nogil:

    cdef cppclass TermStructure:
        TermStructure(DayCounter& dc) except +
        DayCounter dayCounter()
        Time timeFromReference(Date& d)
        Date referenceDate()
        Date maxDate()
        Time maxTime()
        Calendar calendar()
        Natural settlementDays() except +

```

## Detailed Analysis

### Classes Defined

- `TermStructure`

## Keywords Extracted

3 keywords identified (see `_termstructure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `DayCounter`
- `Natural`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
