# Documentation: _xoshiro256starstaruniformrng.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/_xoshiro256starstaruniformrng.pxd`
- **Size:** 464 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 12

## Source Code

```cython
from libc.stdint cimport uint64_t
from quantlib.types cimport Real
from quantlib.methods.montecarlo._sample cimport Sample

cdef extern from 'ql/math/randomnumbers/xoshiro256starstaruniformrng.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Xoshiro256StarStarUniformRng:
        ctypedef Sample[Real] sample_type
        Xoshiro256StarStarUniformRng(uint64_t seed) #=0
        sample_type next() const
        Real nextReal() const
        uint64_t nextInt64()

```

## Detailed Analysis

### Classes Defined

- `Xoshiro256StarStarUniformRng`

## Keywords Extracted

4 keywords identified (see `_xoshiro256starstaruniformrng.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `Sample`
- `libc.stdint`
- `quantlib.methods.montecarlo._sample`
- `quantlib.types`
- `uint64_t`

---
*Generated: 2025-11-18 08:04:21*
