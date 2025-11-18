# Documentation: _defines.pxd

## File Metadata

- **Path:** `quantlib/_defines.pxd`
- **Size:** 213 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 7
- Lines of code: 8

## Source Code

```cython
cdef extern from 'ql/qldefines.hpp':
    cdef int QL_MIN_INTEGER
    cdef int QL_MAX_INTEGER
    cdef double QL_MIN_REAL
    cdef double QL_MAX_REAL
    cdef double QL_MIN_POSITIVE_REAL
    cdef double QL_EPSILON

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

9 keywords identified (see `_defines.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
