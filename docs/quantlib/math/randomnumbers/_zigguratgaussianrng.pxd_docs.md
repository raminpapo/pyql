# Documentation: _zigguratgaussianrng.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/_zigguratgaussianrng.pxd`
- **Size:** 388 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 10

## Source Code

```cython
from quantlib.types cimport Real
from quantlib.methods.montecarlo._sample cimport Sample

cdef extern from 'ql/math/randomnumbers/zigguratgaussianrng.hpp' namespace 'QuantLib' nogil:
    cdef cppclass ZigguratGaussianRng[RNG]:
        ctypedef Sample[Real] sample_type
        ZigguratGaussianRng(const RNG& uint64Generator)
        sample_type next() const
        Real nextReal() const

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

5 keywords identified (see `_zigguratgaussianrng.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `Sample`
- `quantlib.methods.montecarlo._sample`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
