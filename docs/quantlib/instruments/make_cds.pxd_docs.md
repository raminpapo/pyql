# Documentation: make_cds.pxd

## File Metadata

- **Path:** `quantlib/instruments/make_cds.pxd`
- **Size:** 111 bytes (5 lines)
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
from . cimport _make_cds

cdef class MakeCreditDefaultSwap:
    cdef _make_cds.MakeCreditDefaultSwap* _thisptr

```

## Detailed Analysis

### Classes Defined

- `MakeCreditDefaultSwap`

## Keywords Extracted

3 keywords identified (see `make_cds.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_make_cds`

---
*Generated: 2025-11-18 08:04:21*
