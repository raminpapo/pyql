# Documentation: weekends_only.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/weekends_only.pyx`
- **Size:** 415 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    '''Calendar for reproducing SNAC computations.

    This calendar has no bank holidays except for weekends (Saturdays and Sundays)
    as required by ISDA for calculating conventional CDS spreads.

    '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 15

## Source Code

```cython
cimport quantlib.time.calendars._weekends_only as _wo
from quantlib.time.calendar cimport Calendar


cdef class WeekendsOnly(Calendar):
    '''Calendar for reproducing SNAC computations.

    This calendar has no bank holidays except for weekends (Saturdays and Sundays)
    as required by ISDA for calculating conventional CDS spreads.

    '''

    def __cinit__(self):
        self._thisptr = _wo.WeekendsOnly()

```

## Detailed Analysis

### Classes Defined

- `WeekendsOnly`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

6 keywords identified (see `weekends_only.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time.calendar`
- `quantlib.time.calendars._weekends_only`

---
*Generated: 2025-11-18 08:04:21*
