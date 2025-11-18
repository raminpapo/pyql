# Documentation: _interpolations.pxd

## File Metadata

- **Path:** `quantlib/math/_interpolations.pxd`
- **Size:** 979 bytes (39 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 7
- Functions/Methods: 14
- Lines of code: 39

## Source Code

```cython
cdef extern from 'ql/math/interpolations/backwardflatinterpolation.hpp' namespace 'QuantLib' nogil:

    cdef cppclass BackwardFlat:
        pass


cdef extern from 'ql/math/interpolations/loginterpolation.hpp' namespace 'QuantLib' nogil:

    cdef cppclass LogLinear:
        pass


cdef extern from 'ql/math/interpolations/linearinterpolation.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Linear:
        pass


cdef extern from 'ql/math/interpolations/bilinearinterpolation.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Bilinear:
        pass


cdef extern from 'ql/math/interpolations/bicubicsplineinterpolation.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Bicubic:
        pass

cdef extern from 'ql/math/interpolations/sabrinterpolation.hpp' namespace 'QuantLib' nogil:

    cdef cppclass SABRInterpolation:
        pass

cdef extern from 'ql/math/interpolations/cubicinterpolation.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Cubic:
        pass

```

## Detailed Analysis

### Classes Defined

- `BackwardFlat`
- `LogLinear`
- `Linear`
- `Bilinear`
- `Bicubic`
- `SABRInterpolation`
- `Cubic`

## Keywords Extracted

9 keywords identified (see `_interpolations.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
