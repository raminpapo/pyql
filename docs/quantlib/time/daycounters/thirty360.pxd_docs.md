# Documentation: thirty360.pxd

## File Metadata

- **Path:** `quantlib/time/daycounters/thirty360.pxd`
- **Size:** 361 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 17

## Source Code

```cython
from quantlib.time.daycounter cimport DayCounter

cdef class Thirty360(DayCounter):
    pass

cdef extern from 'ql/time/daycounters/thirty360.hpp' namespace 'QuantLib::Thirty360' nogil:
    cpdef enum Convention:
         USA
         BondBasis
         European
         EurobondBasis
         Italian
         German
         ISMA
         ISDA
         NASD

```

## Detailed Analysis

### Classes Defined

- `Thirty360`

## Keywords Extracted

8 keywords identified (see `thirty360.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DayCounter`
- `quantlib.time.daycounter`

---
*Generated: 2025-11-18 08:04:21*
