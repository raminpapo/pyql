# Documentation: _time_series.pxd

## File Metadata

- **Path:** `quantlib/_time_series.pxd`
- **Size:** 487 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 15

## Source Code

```cython
include 'types.pxi'
from libcpp.map cimport map
from quantlib.time._date cimport Date
from libcpp.vector cimport vector
from libcpp cimport bool

cdef extern from "ql/timeseries.hpp" namespace "QuantLib" nogil:
    cdef cppclass TimeSeries[T](map[Date,T]):
        TimeSeries()
        TimeSeries(vector[Date].iterator dBegin, vector[Date].iterator dEnd, vector[T].iterator vBegin)
        Date firstDate()
        Date lastDate()
        vector[T] values()
        vector[Date] dates()

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_time_series.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `bool`
- `libcpp`
- `libcpp.map`
- `libcpp.vector`
- `map`
- `quantlib.time._date`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
