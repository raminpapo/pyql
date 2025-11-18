# Documentation: futuresconvadjustmentquote.pxd

## File Metadata

- **Path:** `quantlib/quotes/futuresconvadjustmentquote.pxd`
- **Size:** 182 bytes (6 lines)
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
from ..quote cimport Quote
from . cimport _futuresconvadjustmentquote as _fcaq

cdef class FuturesConvAdjustmentQuote(Quote):
    cdef _fcaq.FuturesConvAdjustmentQuote* as_ptr(self)

```

## Detailed Analysis

### Classes Defined

- `FuturesConvAdjustmentQuote`

## Keywords Extracted

3 keywords identified (see `futuresconvadjustmentquote.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..quote`
- `Quote`
- `_futuresconvadjustmentquote`

---
*Generated: 2025-11-18 08:04:21*
