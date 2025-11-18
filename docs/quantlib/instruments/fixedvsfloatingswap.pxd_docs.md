# Documentation: fixedvsfloatingswap.pxd

## File Metadata

- **Path:** `quantlib/instruments/fixedvsfloatingswap.pxd`
- **Size:** 171 bytes (6 lines)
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
from .swap cimport Swap
from . cimport _fixedvsfloatingswap

cdef class FixedVsFloatingSwap(Swap):
    cdef inline _fixedvsfloatingswap.FixedVsFloatingSwap* get_ptr(self)

```

## Detailed Analysis

### Classes Defined

- `FixedVsFloatingSwap`

## Keywords Extracted

3 keywords identified (see `fixedvsfloatingswap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.swap`
- `Swap`
- `_fixedvsfloatingswap`

---
*Generated: 2025-11-18 08:04:21*
