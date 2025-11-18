# Documentation: _bootstraptraits.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_bootstraptraits.pxd`
- **Size:** 221 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 4
- Lines of code: 11

## Source Code

```cython
cdef extern from 'ql/termstructures/yield/bootstraptraits.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Discount:
        pass

    cdef cppclass ZeroYield:
        pass

    cdef cppclass ForwardRate:
        pass

```

## Detailed Analysis

### Classes Defined

- `Discount`
- `ZeroYield`
- `ForwardRate`

## Keywords Extracted

5 keywords identified (see `_bootstraptraits.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
