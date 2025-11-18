# Documentation: pseudosqrt.pxd

## File Metadata

- **Path:** `quantlib/math/matrixutilities/pseudosqrt.pxd`
- **Size:** 474 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 3
- Lines of code: 13

## Source Code

```cython
from .._matrix cimport Matrix

cdef extern from 'ql/math/matrixutilities/pseudosqrt.hpp' namespace 'QuantLib::SalvagingAlgorithm':
    cpdef enum SalvagingAlgorithm "QuantLib::SalvagingAlgorithm::Type":
        Nothing "QuantLib::SalvagingAlgorithm::None"
        Spectral
        Hypersphere
        LowerDiagonal
        Higham

cdef extern from 'ql/math/matrixutilities/pseudosqrt.hpp' namespace 'QuantLib':
    const Matrix pseudoSqrt(const Matrix&, SalvagingAlgorithm)

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `pseudosqrt.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._matrix`
- `Matrix`

---
*Generated: 2025-11-18 08:04:21*
