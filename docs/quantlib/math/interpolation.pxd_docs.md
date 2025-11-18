# Documentation: interpolation.pxd

## File Metadata

- **Path:** `quantlib/math/interpolation.pxd`
- **Size:** 336 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 8
- Lines of code: 19

## Source Code

```cython
cimport cython
from . cimport _interpolations as _intpl

@cython.final
cdef class Linear:
    cdef _intpl.Linear _thisptr

@cython.final
cdef class LogLinear:
    cdef _intpl.LogLinear _thisptr

@cython.final
cdef class BackwardFlat:
    cdef _intpl.BackwardFlat _thisptr

@cython.final
cdef class Cubic:
    cdef _intpl.Cubic _thisptr

```

## Detailed Analysis

### Classes Defined

- `Linear`
- `LogLinear`
- `BackwardFlat`
- `Cubic`

## Keywords Extracted

6 keywords identified (see `interpolation.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_interpolations`
- `cython`

---
*Generated: 2025-11-18 08:04:21*
