# Documentation: _germany.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_germany.pxd`
- **Size:** 228 bytes (9 lines)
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

cdef extern from 'ql/time/calendars/germany.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Germany(Calendar):
        enum Market:
            pass
        Germany(Market mkt)


```

## Detailed Analysis

### Classes Defined

- `Germany`

## Keywords Extracted

3 keywords identified (see `_germany.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
