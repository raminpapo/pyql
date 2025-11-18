# Documentation: compounding.pxd

## File Metadata

- **Path:** `quantlib/compounding.pxd`
- **Size:** 217 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
cdef extern from "ql/compounding.hpp" namespace "QuantLib" nogil:
    cpdef enum Compounding:
        Simple = 0
        Continuous = 1
        Compounded = 2
        SimpleThenCompounded
        CompoundedThenSimple

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `compounding.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
