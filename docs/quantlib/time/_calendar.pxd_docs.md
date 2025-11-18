# Documentation: _calendar.pxd

## File Metadata

- **Path:** `quantlib/time/_calendar.pxd`
- **Size:** 1,422 bytes (36 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 36

## Source Code

```cython
from quantlib.types cimport *

from libcpp cimport bool
from libcpp.string cimport string
from libcpp.vector cimport vector

from ._date cimport Date, Weekday
from ._period cimport Period, TimeUnit
from .businessdayconvention cimport BusinessDayConvention

cdef extern from 'ql/time/calendar.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Calendar:
            Calendar()
            Calendar(Calendar&)
            string name()
            bool empty()
            bool isHoliday(Date& d)
            bool isBusinessDay(Date& d)
            bool isWeekend(Weekday wd)
            bool isEndOfMonth(Date& d)
            void addHoliday(Date& d)
            void removeHoliday(Date& d)
            long businessDaysBetween(Date& d1, Date& d2, bool includeFirst,
                    bool includeLast)
            Date endOfMonth(Date& d)
            Date adjust(Date&, BusinessDayConvention convention)
            Date advance(Date&, Integer n, TimeUnit unit, BusinessDayConvention convention, bool endOfMonth)
            Date advance(Date& date, Period& period, BusinessDayConvention convention, bool endOfMonth)
            bool operator==(Calendar&)
            bool operator!=(Calendar&)

            vector[Date] holidayList(const Date& from_date, const Date& to_date, int includeWeekEnds)
            vector[Date] businessDayList(const Date& from_date,
                                         const Date& to)

```

## Detailed Analysis

### Classes Defined

- `Calendar`

## Keywords Extracted

3 keywords identified (see `_calendar.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._date`
- `._period`
- `.businessdayconvention`
- `BusinessDayConvention`
- `Date`
- `Period`
- `bool`
- `libcpp`
- `libcpp.string`
- `libcpp.vector`
- `quantlib.types`
- `string`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
