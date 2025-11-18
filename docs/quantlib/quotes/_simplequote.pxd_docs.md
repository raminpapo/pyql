# Documentation: _simplequote.pxd

## File Metadata

- **Path:** `quantlib/quotes/_simplequote.pxd`
- **Size:** 268 bytes (10 lines)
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
from quantlib._quote cimport Quote

cdef extern from 'ql/quotes/simplequote.hpp' namespace 'QuantLib' nogil:

    cdef cppclass SimpleQuote(Quote):
        SimpleQuote(Real value)
        Real setValue(Real value)
        void reset()

```

## Detailed Analysis

### Classes Defined

- `SimpleQuote`

## Keywords Extracted

3 keywords identified (see `_simplequote.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Quote`
- `Real`
- `quantlib._quote`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
