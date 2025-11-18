# Documentation: _mt19937uniformrng.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/_mt19937uniformrng.pxd`
- **Size:** 149 bytes (4 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 4

## Source Code

```cython
cdef extern from 'ql/math/randomnumbers/mt19937uniformrng.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MersenneTwisterUniformRng:
        pass

```

## Detailed Analysis

### Classes Defined

- `MersenneTwisterUniformRng`

## Keywords Extracted

3 keywords identified (see `_mt19937uniformrng.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
