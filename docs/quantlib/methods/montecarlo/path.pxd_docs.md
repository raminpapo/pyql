# Documentation: path.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/path.pxd`
- **Size:** 69 bytes (5 lines)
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
from . cimport _path

cdef class Path:
    cdef _path.Path* _thisptr

```

## Detailed Analysis

### Classes Defined

- `Path`

## Keywords Extracted

3 keywords identified (see `path.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_path`

---
*Generated: 2025-11-18 08:04:21*
