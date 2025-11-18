# Documentation: _united_kingdom.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_united_kingdom.pxd`
- **Size:** 240 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from quantlib.time._calendar cimport Calendar


cdef extern from 'ql/time/calendars/unitedkingdom.hpp' namespace 'QuantLib':
    cdef cppclass UnitedKingdom(Calendar):
        enum Market:
            pass
        UnitedKingdom(Market mkt)

```

## Detailed Analysis

### Classes Defined

- `UnitedKingdom`

## Keywords Extracted

3 keywords identified (see `_united_kingdom.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
