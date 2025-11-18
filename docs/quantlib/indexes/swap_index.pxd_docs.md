# Documentation: swap_index.pxd

## File Metadata

- **Path:** `quantlib/indexes/swap_index.pxd`
- **Size:** 178 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from quantlib.indexes.interest_rate_index cimport InterestRateIndex

cdef class SwapIndex(InterestRateIndex):
    pass

cdef class OvernightIndexedSwapIndex(SwapIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `SwapIndex`
- `OvernightIndexedSwapIndex`

## Keywords Extracted

3 keywords identified (see `swap_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `InterestRateIndex`
- `quantlib.indexes.interest_rate_index`

---
*Generated: 2025-11-18 08:04:21*
