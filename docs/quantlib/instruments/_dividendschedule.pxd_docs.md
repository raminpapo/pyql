# Documentation: _dividendschedule.pxd

## File Metadata

- **Path:** `quantlib/instruments/_dividendschedule.pxd`
- **Size:** 268 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 7

## Source Code

```cython
from libcpp.vector cimport vector
from quantlib.handle cimport shared_ptr
from quantlib.cashflows._dividend cimport Dividend

cdef extern from 'ql/instruments/dividendschedule.hpp' namespace 'QuantLib' nogil:
    ctypedef vector[shared_ptr[Dividend]] DividendSchedule

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `_dividendschedule.pxd_kw.md`)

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
