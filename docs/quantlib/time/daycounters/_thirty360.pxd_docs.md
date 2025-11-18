# Documentation: _thirty360.pxd

## File Metadata

- **Path:** `quantlib/time/daycounters/_thirty360.pxd`
- **Size:** 320 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 11

## Source Code

```cython
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._date cimport Date

cdef extern from 'ql/time/daycounters/thirty360.hpp' namespace 'QuantLib':

    cdef cppclass Thirty360(DayCounter):
        enum Convention:
            pass
        Thirty360(Convention c)
        Thirty360(Convention c, Date d)

```

## Detailed Analysis

### Classes Defined

- `Thirty360`

## Keywords Extracted

3 keywords identified (see `_thirty360.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `DayCounter`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
