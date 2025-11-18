# Documentation: united_kingdom.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/united_kingdom.pxd`
- **Size:** 173 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 7

## Source Code

```cython
cdef extern from 'ql/time/calendars/unitedkingdom.hpp' namespace 'QuantLib::UnitedKingdom':

    cpdef enum class Market:
        Settlement
        Exchange
        Metals

```

## Detailed Analysis

### Classes Defined

- `Market`

## Keywords Extracted

3 keywords identified (see `united_kingdom.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
