# Documentation: _poland.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_poland.pxd`
- **Size:** 164 bytes (6 lines)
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
from .._calendar cimport Calendar

cdef extern from 'ql/time/calendars/poland.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Poland(Calendar):
        Poland()

```

## Detailed Analysis

### Classes Defined

- `Poland`

## Keywords Extracted

3 keywords identified (see `_poland.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._calendar`
- `Calendar`

---
*Generated: 2025-11-18 08:04:21*
