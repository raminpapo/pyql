# Documentation: _canada.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_canada.pxd`
- **Size:** 219 bytes (9 lines)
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


cdef extern from 'ql/time/calendars/canada.hpp' namespace 'QuantLib':
    cdef cppclass Canada(Calendar):
        enum Market:
            pass
        Canada(Market mkt)

```

## Detailed Analysis

### Classes Defined

- `Canada`

## Keywords Extracted

3 keywords identified (see `_canada.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
