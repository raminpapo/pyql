# Documentation: sobol_rsg.pxd

## File Metadata

- **Path:** `quantlib/math/randomnumbers/sobol_rsg.pxd`
- **Size:** 87 bytes (5 lines)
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
from . cimport _sobol_rsg

cdef class SobolRsg:
    cdef _sobol_rsg.SobolRsg* _thisptr

```

## Detailed Analysis

### Classes Defined

- `SobolRsg`

## Keywords Extracted

3 keywords identified (see `sobol_rsg.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_sobol_rsg`

---
*Generated: 2025-11-18 08:04:21*
