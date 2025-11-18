# Documentation: germany.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/germany.pyx`
- **Size:** 431 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    ''' Germany calendars.
   '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 16

## Source Code

```cython
cimport quantlib.time.calendars._germany as _gm
from quantlib.time.calendar cimport Calendar

cdef class Germany(Calendar):
    ''' Germany calendars.
   '''
    Settlement = Market.Settlement
    FrankfurtStockExchange = Market.FrankfurtStockExchange
    Xetra = Market.Xetra
    Eurex = Market.Eurex
    Euwax = Market.Euwax

    def __cinit__(self, Market market=Market.Settlement):

        self._thisptr = _gm.Germany(market)

```

## Detailed Analysis

### Classes Defined

- `Germany`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `germany.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time.calendar`
- `quantlib.time.calendars._germany`

---
*Generated: 2025-11-18 08:04:21*
