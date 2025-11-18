# Documentation: swap_spread_index.pxd

## File Metadata

- **Path:** `quantlib/experimental/coupons/swap_spread_index.pxd`
- **Size:** 125 bytes (5 lines)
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
from quantlib.indexes.interest_rate_index cimport InterestRateIndex

cdef class SwapSpreadIndex(InterestRateIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `SwapSpreadIndex`

## Keywords Extracted

2 keywords identified (see `swap_spread_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `InterestRateIndex`
- `quantlib.indexes.interest_rate_index`

---
*Generated: 2025-11-18 08:04:21*
