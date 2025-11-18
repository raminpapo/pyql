# Documentation: observable.pxd

## File Metadata

- **Path:** `quantlib/observable.pxd`
- **Size:** 241 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 9

## Source Code

```cython
from ._observable cimport PyObserver, Observable as QlObservable
from .handle cimport shared_ptr

cdef class Observable:
    cdef shared_ptr[QlObservable] as_observable(self) noexcept nogil

cdef class Observer:
    cdef PyObserver _thisptr

```

## Detailed Analysis

### Classes Defined

- `Observable`
- `Observer`

## Keywords Extracted

5 keywords identified (see `observable.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._observable`
- `.handle`
- `PyObserver`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
