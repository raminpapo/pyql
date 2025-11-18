# Documentation: vanillaswap.pxd

## File Metadata

- **Path:** `quantlib/instruments/vanillaswap.pxd`
- **Size:** 109 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from .fixedvsfloatingswap cimport FixedVsFloatingSwap

cdef class VanillaSwap(FixedVsFloatingSwap):
    pass

```

## Detailed Analysis

### Classes Defined

- `VanillaSwap`

## Keywords Extracted

2 keywords identified (see `vanillaswap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.fixedvsfloatingswap`
- `FixedVsFloatingSwap`

---
*Generated: 2025-11-18 08:04:21*
