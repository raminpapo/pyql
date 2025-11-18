# Documentation: simple.pxd

## File Metadata

- **Path:** `quantlib/time/daycounters/simple.pxd`
- **Size:** 337 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 5
- Functions/Methods: 5
- Lines of code: 19

## Source Code

```cython
cimport quantlib.time._daycounter as _daycounter
from quantlib.time.daycounter cimport DayCounter


cdef class Actual365Fixed(DayCounter):
    pass

cdef class Actual360(DayCounter):
    pass

cdef class Business252(DayCounter):
    pass

cdef class OneDayCounter(DayCounter):
    pass

cdef class SimpleDayCounter(DayCounter):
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

6 keywords identified (see `simple.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DayCounter`
- `quantlib.time._daycounter`
- `quantlib.time.daycounter`

---
*Generated: 2025-11-18 08:04:21*
