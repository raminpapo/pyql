# Documentation: _japan.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_japan.pxd`
- **Size:** 168 bytes (7 lines)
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

cdef extern from 'ql/time/calendars/japan.hpp' namespace 'QuantLib':
    cdef cppclass Japan(Calendar):
        Japan()


```

## Detailed Analysis

### Classes Defined

- `Japan`

## Keywords Extracted

3 keywords identified (see `_japan.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
