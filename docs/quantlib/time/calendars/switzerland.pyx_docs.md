# Documentation: switzerland.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/switzerland.pyx`
- **Size:** 278 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    ''' Swiss calendars.
   '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 12

## Source Code

```cython
cimport quantlib.time._calendar as _calendar
cimport quantlib.time.calendars._switzerland as _sw
from quantlib.time.calendar cimport Calendar

cdef class Switzerland(Calendar):
    ''' Swiss calendars.
   '''

    def __cinit__(self):

        self._thisptr = _sw.Switzerland()

```

## Detailed Analysis

### Classes Defined

- `Switzerland`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `switzerland.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`
- `quantlib.time.calendar`
- `quantlib.time.calendars._switzerland`

---
*Generated: 2025-11-18 08:04:21*
