# Documentation: pseudosqrt.pyx

## File Metadata

- **Path:** `quantlib/math/matrixutilities/pseudosqrt.pyx`
- **Size:** 283 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from ..matrix cimport Matrix
from libcpp.utility cimport move
from .._matrix cimport Matrix as QlMatrix

def pseudo_sqrt(Matrix m, SalvagingAlgorithm algo=Nothing):
    cdef Matrix r = Matrix.__new__(Matrix)
    r._thisptr = move[QlMatrix](pseudoSqrt(m._thisptr, algo))
    return r

```

## Detailed Analysis


### Functions/Methods

- `pseudo_sqrt()`

## Keywords Extracted

2 keywords identified (see `pseudosqrt.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.._matrix`
- `..matrix`
- `Matrix`
- `libcpp.utility`
- `move`

---
*Generated: 2025-11-18 08:04:21*
