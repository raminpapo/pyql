# Documentation: _actual_actual.pxd

## File Metadata

- **Path:** `quantlib/time/daycounters/_actual_actual.pxd`
- **Size:** 364 bytes (11 lines)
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
from quantlib.time._schedule cimport Schedule


cdef extern from 'ql/time/daycounters/actualactual.hpp' namespace 'QuantLib' nogil:
    cdef cppclass ActualActual(DayCounter):
        enum Convention:
            pass
        ActualActual(Convention c)
        ActualActual(Convention c, const Schedule& schedule)

```

## Detailed Analysis

### Classes Defined

- `ActualActual`

## Keywords Extracted

3 keywords identified (see `_actual_actual.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DayCounter`
- `Schedule`
- `quantlib.time._daycounter`
- `quantlib.time._schedule`

---
*Generated: 2025-11-18 08:04:21*
