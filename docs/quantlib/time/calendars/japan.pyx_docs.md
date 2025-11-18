# Documentation: japan.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/japan.pyx`
- **Size:** 260 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    ''' Japan calendars.
   '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 12

## Source Code

```cython
cimport quantlib.time._calendar as _calendar
cimport quantlib.time.calendars._japan as _jp
from quantlib.time.calendar cimport Calendar

cdef class Japan(Calendar):
    ''' Japan calendars.
   '''

    def __cinit__(self):

        self._thisptr = _jp.Japan()

```

## Detailed Analysis

### Classes Defined

- `Japan`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `japan.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`
- `quantlib.time.calendar`
- `quantlib.time.calendars._japan`

---
*Generated: 2025-11-18 08:04:21*
