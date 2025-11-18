# Documentation: actual_actual.pxd

## File Metadata

- **Path:** `quantlib/time/daycounters/actual_actual.pxd`
- **Size:** 318 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 16

## Source Code

```cython
from quantlib.time.daycounter cimport DayCounter


cdef class ActualActual(DayCounter):
    pass

cdef extern from 'ql/time/daycounters/actualactual.hpp' namespace 'QuantLib::ActualActual':
    cpdef enum Convention:
        ISMA
        Bond
        ISDA
        Historical
        Actual365
        AFB
        Euro

```

## Detailed Analysis

### Classes Defined

- `ActualActual`

## Keywords Extracted

7 keywords identified (see `actual_actual.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DayCounter`
- `quantlib.time.daycounter`

---
*Generated: 2025-11-18 08:04:21*
