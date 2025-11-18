# Documentation: germany.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/germany.pxd`
- **Size:** 238 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""Germany calendar

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
cdef extern from "ql/time/calendars/germany.hpp" namespace "QuantLib::Germany" nogil:
    cpdef enum class Market:
        """Germany calendar"""
        Settlement
        FrankfurtStockExchange
        Xetra
        Eurex
        Euwax

```

## Detailed Analysis

### Classes Defined

- `Market`

## Keywords Extracted

3 keywords identified (see `germany.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
