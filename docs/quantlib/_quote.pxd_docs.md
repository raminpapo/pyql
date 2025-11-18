# Documentation: _quote.pxd

## File Metadata

- **Path:** `quantlib/_quote.pxd`
- **Size:** 262 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```cython
from quantlib.types cimport Real
from libcpp cimport bool
from ._observable cimport Observable

cdef extern from 'ql/quote.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Quote(Observable):
        Quote()
        Real value() except +
        bool isValid()

```

## Detailed Analysis

### Classes Defined

- `Quote`

## Keywords Extracted

3 keywords identified (see `_quote.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._observable`
- `Observable`
- `Real`
- `bool`
- `libcpp`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
