# Documentation: _switzerland.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_switzerland.pxd`
- **Size:** 186 bytes (7 lines)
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
from quantlib.time._calendar cimport Calendar

cdef extern from 'ql/time/calendars/switzerland.hpp' namespace 'QuantLib':
    cdef cppclass Switzerland(Calendar):
        Switzerland()


```

## Detailed Analysis

### Classes Defined

- `Switzerland`

## Keywords Extracted

3 keywords identified (see `_switzerland.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
