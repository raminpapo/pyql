# Documentation: target.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/target.pyx`
- **Size:** 512 bytes (21 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    '''TARGET calendar

    Holidays (see http://www.ecb.int):

     * Saturdays
     * Sundays
     * New Year's Day, January 1st
     * Good Friday (since 2000)
     * Easter Monday (since 2000)
     * Labour Day, May 1st (since 2000)
     * Christmas, December 25th
     * Day of Goodwill, December 26th (since 2000)
     * December 31st (1998, 1999, and 2001)
    '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 21

## Source Code

```cython
cimport quantlib.time.calendars._target as _tg

cdef class TARGET(Calendar):
    '''TARGET calendar

    Holidays (see http://www.ecb.int):

     * Saturdays
     * Sundays
     * New Year's Day, January 1st
     * Good Friday (since 2000)
     * Easter Monday (since 2000)
     * Labour Day, May 1st (since 2000)
     * Christmas, December 25th
     * Day of Goodwill, December 26th (since 2000)
     * December 31st (1998, 1999, and 2001)
    '''

    def __cinit__(self):
        self._thisptr = _tg.TARGET()

```

## Detailed Analysis

### Classes Defined

- `TARGET`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `target.pyx_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.time.calendars._target`

---
*Generated: 2025-11-18 08:04:21*
