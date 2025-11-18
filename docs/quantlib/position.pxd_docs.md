# Documentation: position.pxd

## File Metadata

- **Path:** `quantlib/position.pxd`
- **Size:** 148 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 5

## Source Code

```cython
cdef extern from "ql/position.hpp" namespace "QuantLib" nogil:
    cpdef enum class Position "QuantLib::Position::Type":
        Long
        Short

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `position.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
