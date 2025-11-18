# Documentation: _observable.pxd

## File Metadata

- **Path:** `quantlib/_observable.pxd`
- **Size:** 497 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 5
- Lines of code: 17

## Source Code

```cython
from .handle cimport shared_ptr
from .types cimport Size

cdef extern from 'ql/patterns/observable.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Observable:
        pass

    cdef cppclass Observer:
        Observer()
        void registerWith(const shared_ptr[Observable]&)
        Size unregisterWith(const shared_ptr[Observable]&)

cdef extern from 'cpp_layer/observable.hpp' nogil:
    cdef cppclass PyObserver(Observer):
        PyObserver()
        PyObserver(object callback) except +

```

## Detailed Analysis

### Classes Defined

- `Observable`
- `Observer`
- `PyObserver`

## Keywords Extracted

5 keywords identified (see `_observable.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.handle`
- `.types`
- `Size`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
