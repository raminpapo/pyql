# Documentation: _weekends_only.pxd

## File Metadata

- **Path:** `quantlib/time/calendars/_weekends_only.pxd`
- **Size:** 188 bytes (6 lines)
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

cdef extern from 'ql/time/calendars/weekendsonly.hpp' namespace 'QuantLib':
    cdef cppclass WeekendsOnly(Calendar):
        WeekendsOnly()

```

## Detailed Analysis

### Classes Defined

- `WeekendsOnly`

## Keywords Extracted

3 keywords identified (see `_weekends_only.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
