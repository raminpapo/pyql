# Documentation: _index.pxd

## File Metadata

- **Path:** `quantlib/_index.pxd`
- **Size:** 1,218 bytes (34 lines)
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
- Lines of code: 34

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include 'types.pxi'

from libcpp cimport bool
from libcpp.string cimport string
from libcpp.vector cimport vector

from quantlib._observable cimport Observable
from quantlib._time_series cimport TimeSeries
from quantlib.time._calendar cimport Calendar
from quantlib.time._date cimport Date


cdef extern from 'ql/index.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Index(Observable):
        string name()
        Calendar& fixingCalendar()
        bool isValidFixingDate(Date& fixingDate)
        Rate fixing(Date& fixingDate, bool forecastTodaysFixing) except +
        void addFixing(Date& fixingDate, Real fixing, bool forceOverwrite) except +
        void addFixings(vector[Date].iterator dBegin, vector[Date].iterator dEnd, vector[Real].iterator vBegin, bool forceOverwrite) except +
        TimeSeries[Real] timeSeries()
        void clearFixings()
        bool hasHistoricalFixing(const Date& fixingDate)

```

## Detailed Analysis

### Classes Defined

- `Index`

## Keywords Extracted

11 keywords identified (see `_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `Observable`
- `TimeSeries`
- `bool`
- `libcpp`
- `libcpp.string`
- `libcpp.vector`
- `quantlib._observable`
- `quantlib._time_series`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `string`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
