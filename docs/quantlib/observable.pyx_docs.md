# Documentation: observable.pyx

## File Metadata

- **Path:** `quantlib/observable.pyx`
- **Size:** 493 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 6
- Lines of code: 15

## Source Code

```cython
from ._observable cimport Observable as QlObservable

cdef class Observable:
    cdef shared_ptr[QlObservable] as_observable(self) noexcept nogil:
        pass

cdef class Observer:
    def __init__(self, object callback):
        self._thisptr = PyObserver(callback)
    def register_with(self, Observable obj not None):
        self._thisptr.registerWith(obj.as_observable())

    def unregister_with(self, Observable obj not None):
        self._thisptr.unregisterWith(obj.as_observable())

```

## Detailed Analysis

### Classes Defined

- `Observable`
- `Observer`

### Functions/Methods

- `__init__()`
- `register_with()`
- `unregister_with()`

## Keywords Extracted

7 keywords identified (see `observable.pyx_kw.md`)

## Related Files

**Imported modules:**

- `._observable`
- `Observable`

---
*Generated: 2025-11-18 08:04:21*
