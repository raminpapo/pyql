# Documentation: _interest_rate_index.pxd

## File Metadata

- **Path:** `quantlib/indexes/_interest_rate_index.pxd`
- **Size:** 1,521 bytes (46 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 46

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../types.pxi'
from libcpp cimport bool
from libcpp.string cimport string

from quantlib._index cimport Index
from quantlib.time._date cimport Date
from quantlib.time._period cimport Period
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.currency._currency cimport Currency


cdef extern from 'ql/indexes/interestrateindex.hpp' namespace 'QuantLib' nogil:

    cdef cppclass InterestRateIndex(Index):
        InterestRateIndex(string& familyName,
                         Period& tenor,
                         Natural settlementDays,
                         Currency& currency,
                         Calendar& fixingCalendar,
                         DayCounter& dayCounter) nogil
        bool isValidFixingDate(Date& fixingDate)
        Rate fixing(Date& fixingDate,
                    bool forecastTodaysFixing) except +

        Rate forecastFixing(const Date& fixingDate)

        string familyName()
        Period tenor()
        Natural fixingDays()
        Date fixingDate(Date& valueDate)
        Currency& currency()
        DayCounter& dayCounter()

        Date valueDate(Date& fixingDate)
        Date maturityDate(Date& valueDate)

```

## Detailed Analysis

### Classes Defined

- `InterestRateIndex`

## Keywords Extracted

11 keywords identified (see `_interest_rate_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Currency`
- `Date`
- `DayCounter`
- `Index`
- `Period`
- `bool`
- `libcpp`
- `libcpp.string`
- `quantlib._index`
- `quantlib.currency._currency`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `quantlib.time._period`

---
*Generated: 2025-11-18 08:04:21*
