# Documentation: canada.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/canada.pyx`
- **Size:** 257 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    ''' Canada calendars.
   '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```cython
cimport quantlib.time.calendars._canada as _ca
from quantlib.time.calendar cimport Calendar

cdef class Canada(Calendar):
    ''' Canada calendars.
   '''

    def __cinit__(self, Market market=Market.Settlement):
        self._thisptr = _ca.Canada(market)

```

## Detailed Analysis

### Classes Defined

- `Canada`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `canada.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time.calendar`
- `quantlib.time.calendars._canada`

---
*Generated: 2025-11-18 08:04:21*
