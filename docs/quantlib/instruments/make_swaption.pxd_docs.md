# Documentation: make_swaption.pxd

## File Metadata

- **Path:** `quantlib/instruments/make_swaption.pxd`
- **Size:** 133 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
from quantlib.types cimport *
from . cimport _make_swaption

cdef class MakeSwaption:
    cdef _make_swaption.MakeSwaption* _thisptr

```

## Detailed Analysis

### Classes Defined

- `MakeSwaption`

## Keywords Extracted

3 keywords identified (see `make_swaption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_make_swaption`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
