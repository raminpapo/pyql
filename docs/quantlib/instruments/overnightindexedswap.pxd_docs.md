# Documentation: overnightindexedswap.pxd

## File Metadata

- **Path:** `quantlib/instruments/overnightindexedswap.pxd`
- **Size:** 118 bytes (5 lines)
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

cdef class OvernightIndexedSwap(FixedVsFloatingSwap):
    pass

```

## Detailed Analysis

### Classes Defined

- `OvernightIndexedSwap`

## Keywords Extracted

2 keywords identified (see `overnightindexedswap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.fixedvsfloatingswap`
- `FixedVsFloatingSwap`

---
*Generated: 2025-11-18 08:04:21*
