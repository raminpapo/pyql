# Documentation: quote.pxd

## File Metadata

- **Path:** `quantlib/quote.pxd`
- **Size:** 294 bytes (10 lines)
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
cimport quantlib._quote as _qt
from quantlib.handle cimport Handle, shared_ptr
from quantlib.observable cimport Observable

cdef class Quote(Observable):
    cdef shared_ptr[_qt.Quote] _thisptr
    cdef Handle[_qt.Quote] handle(self)
    @staticmethod
    cdef Handle[_qt.Quote] empty_handle()

```

## Detailed Analysis

### Classes Defined

- `Quote`

## Keywords Extracted

4 keywords identified (see `quote.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `Observable`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.observable`

---
*Generated: 2025-11-18 08:04:21*
