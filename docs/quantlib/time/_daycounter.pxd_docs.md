# Documentation: _daycounter.pxd

## File Metadata

- **Path:** `quantlib/time/_daycounter.pxd`
- **Size:** 572 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 19

## Source Code

```cython
from quantlib.types cimport Time
from libcpp cimport bool
from libcpp.string cimport string
from ._date cimport Date, serial_type
from ._calendar cimport Calendar


cdef extern from 'ql/time/daycounter.hpp' namespace 'QuantLib':

    cdef cppclass DayCounter:
        DayCounter() nogil
        DayCounter(const DayCounter&) nogil
        bool empty()
        string name() except +
        serial_type dayCount(Date&, Date&) except +
        Time yearFraction(Date&, Date&, Date&, Date&) except +
        bool operator==(DayCounter&)
        bool operator!=(DayCounter&)

```

## Detailed Analysis

### Classes Defined

- `DayCounter`

## Keywords Extracted

3 keywords identified (see `_daycounter.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._calendar`
- `._date`
- `Calendar`
- `Date`
- `Time`
- `bool`
- `libcpp`
- `libcpp.string`
- `quantlib.types`
- `string`

---
*Generated: 2025-11-18 08:04:21*
