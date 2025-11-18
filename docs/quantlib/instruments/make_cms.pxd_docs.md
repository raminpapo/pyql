# Documentation: make_cms.pxd

## File Metadata

- **Path:** `quantlib/instruments/make_cms.pxd`
- **Size:** 83 bytes (5 lines)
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
from . cimport _make_cms

cdef class MakeCms:
    cdef _make_cms.MakeCms* _thisptr

```

## Detailed Analysis

### Classes Defined

- `MakeCms`

## Keywords Extracted

3 keywords identified (see `make_cms.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_make_cms`

---
*Generated: 2025-11-18 08:04:21*
