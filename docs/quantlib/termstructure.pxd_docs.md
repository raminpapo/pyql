# Documentation: termstructure.pxd

## File Metadata

- **Path:** `quantlib/termstructure.pxd`
- **Size:** 398 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 10

## Source Code

```cython
from . cimport _termstructure as _ts
from quantlib.observable cimport Observable
from quantlib.handle cimport shared_ptr
from quantlib._observable cimport Observable as QlObservable

cdef class TermStructure(Observable):
    cdef shared_ptr[_ts.TermStructure] _thisptr
    cdef inline _ts.TermStructure* as_ptr(self) except NULL
    cdef shared_ptr[QlObservable] as_observable(self) noexcept nogil

```

## Detailed Analysis

### Classes Defined

- `TermStructure`

## Keywords Extracted

4 keywords identified (see `termstructure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Observable`
- `_termstructure`
- `quantlib._observable`
- `quantlib.handle`
- `quantlib.observable`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
