# Documentation: multipath.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/multipath.pxd`
- **Size:** 89 bytes (5 lines)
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
from . cimport _multipath as _mp

cdef class MultiPath:
    cdef _mp.MultiPath* _thisptr

```

## Detailed Analysis

### Classes Defined

- `MultiPath`

## Keywords Extracted

3 keywords identified (see `multipath.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_multipath`

---
*Generated: 2025-11-18 08:04:21*
