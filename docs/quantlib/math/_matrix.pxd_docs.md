# Documentation: _matrix.pxd

## File Metadata

- **Path:** `quantlib/math/_matrix.pxd`
- **Size:** 642 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 20

## Source Code

```cython
include '../types.pxi'

cdef extern from 'ql/math/matrix.hpp' namespace 'QuantLib':
    cdef cppclass Matrix:
        Matrix()
        Matrix(Size rows, Size columns)
        Matrix(Size rows, Size columns, Real value)
        Matrix(Size rows, Size columns, Real* begin, Real* end)
        Size rows()
        Size columns()
        Real* begin()
        Real* operator[](Size)
        Matrix operator=(const Matrix&)

cdef extern from 'ql/math/matrixutilities/pseudosqrt.hpp' namespace 'QuantLib':
    cdef cppclass SalvagingAlgorithm:
        enum Type:
            pass
    const Matrix pseudoSqrt(const Matrix&, SalvagingAlgorithm.Type)

```

## Detailed Analysis

### Classes Defined

- `Matrix`
- `SalvagingAlgorithm`

## Keywords Extracted

4 keywords identified (see `_matrix.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
