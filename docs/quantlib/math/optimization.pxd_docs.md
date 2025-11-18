# Documentation: optimization.pxd

## File Metadata

- **Path:** `quantlib/math/optimization.pxd`
- **Size:** 309 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 6
- Lines of code: 16

## Source Code

```cython
from . cimport _optimization as _opt

from quantlib.handle cimport shared_ptr

cdef class OptimizationMethod:

    cdef shared_ptr[_opt.OptimizationMethod] _thisptr

cdef class EndCriteria:

    cdef shared_ptr[_opt.EndCriteria] _thisptr

cdef class Constraint:

    cdef shared_ptr[_opt.Constraint] _thisptr

```

## Detailed Analysis

### Classes Defined

- `OptimizationMethod`
- `EndCriteria`
- `Constraint`

## Keywords Extracted

5 keywords identified (see `optimization.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_optimization`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
