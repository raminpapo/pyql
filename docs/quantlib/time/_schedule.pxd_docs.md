# Documentation: _schedule.pxd

## File Metadata

- **Path:** `quantlib/time/_schedule.pxd`
- **Size:** 1,605 bytes (45 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 45

## Source Code

```cython
from quantlib.types cimport Size
from libcpp cimport bool
from libcpp.vector cimport vector
from ._period cimport Period
from ._date cimport Date
from ._calendar cimport Calendar, BusinessDayConvention
from quantlib.handle cimport optional
from .dategeneration cimport DateGeneration
cdef extern from 'ql/time/schedule.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Schedule:
        Schedule()
        Schedule(Schedule&)
        Schedule(Date& effectiveDate,
                 Date& terminationDate,
                 Period& tenor,
                 Calendar& calendar,
                 BusinessDayConvention convention,
                 BusinessDayConvention terminationDateConvention,
                 DateGeneration rule,
                 bool endOfMonth,
                 Date& firstDate,
                 Date& nextToLastDate
        ) except +
        Schedule(vector[Date]& dates,
                 Calendar& calendar,
                 BusinessDayConvention convention,
                 optional[BusinessDayConvention] terminationDateConvention,
                 optional[Period] tenor,
                 optional[DateGeneration] rule,
                 optional[bool] endOfMonth,
                 vector[bool]& isRegular
        ) except +

        Size size()
        Date& at(Size i) except +IndexError
        Date& operator[](Size i)
        Date previousDate(Date& refDate)
        Date nextDate(Date& refDate)
        vector[Date] dates()
        vector[Date].const_iterator begin()
        vector[Date].const_iterator end()

    Date previousTwentieth(const Date& d, DateGeneration rule)

```

## Detailed Analysis

### Classes Defined

- `Schedule`

## Keywords Extracted

3 keywords identified (see `_schedule.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._calendar`
- `._date`
- `._period`
- `.dategeneration`
- `Calendar`
- `Date`
- `DateGeneration`
- `Period`
- `Size`
- `bool`
- `libcpp`
- `libcpp.vector`
- `optional`
- `quantlib.handle`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
