# Documentation: zerocouponswap.pxd

## File Metadata

- **Path:** `quantlib/instruments/zerocouponswap.pxd`
- **Size:** 73 bytes (5 lines)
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
from .swap cimport Swap, Type

cdef class ZeroCouponSwap(Swap):
    pass

```

## Detailed Analysis

### Classes Defined

- `ZeroCouponSwap`

## Keywords Extracted

2 keywords identified (see `zerocouponswap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.swap`
- `Swap`

---
*Generated: 2025-11-18 08:04:21*
