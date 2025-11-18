# Documentation: matrix.pxd

## File Metadata

- **Path:** `quantlib/math/matrix.pxd`
- **Size:** 136 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
from quantlib.math._matrix cimport Matrix as QlMatrix, pseudoSqrt
from . cimport _matrix

cdef class Matrix:
    cdef QlMatrix _thisptr

```

## Detailed Analysis

### Classes Defined

- `Matrix`

## Keywords Extracted

3 keywords identified (see `matrix.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Matrix`
- `_matrix`
- `quantlib.math._matrix`

---
*Generated: 2025-11-18 08:04:21*
