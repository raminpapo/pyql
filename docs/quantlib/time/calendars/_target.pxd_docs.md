# Documentation: _target.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_target.pxd`
- **Size:** 170 bytes (6 lines)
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
from quantlib.time._calendar cimport Calendar

cdef extern from 'ql/time/calendars/target.hpp' namespace 'QuantLib':
    cdef cppclass TARGET(Calendar):
        TARGET()

```

## Detailed Analysis

### Classes Defined

- `TARGET`

## Keywords Extracted

3 keywords identified (see `_target.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
