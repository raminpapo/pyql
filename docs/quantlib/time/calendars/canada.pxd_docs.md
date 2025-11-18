# Documentation: canada.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/canada.pxd`
- **Size:** 203 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
cdef extern from 'ql/time/calendars/canada.hpp' namespace 'QuantLib::Canada':

    cpdef enum class Market:
        Settlement # generic settlement calendar
        TSX # Toronto stock exchange calendar

```

## Detailed Analysis

### Classes Defined

- `Market`

## Keywords Extracted

4 keywords identified (see `canada.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
