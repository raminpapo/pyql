# Documentation: dividendschedule.pxd

## File Metadata

- **Path:** `quantlib/instruments/dividendschedule.pxd`
- **Size:** 202 bytes (7 lines)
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
from libcpp.vector cimport vector
from quantlib.cashflows._dividend cimport Dividend
from quantlib.handle cimport shared_ptr

cdef class DividendSchedule:
    cdef vector[shared_ptr[Dividend]] schedule

```

## Detailed Analysis

### Classes Defined

- `DividendSchedule`

## Keywords Extracted

3 keywords identified (see `dividendschedule.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Dividend`
- `libcpp.vector`
- `quantlib.cashflows._dividend`
- `quantlib.handle`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
