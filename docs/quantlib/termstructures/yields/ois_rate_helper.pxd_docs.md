# Documentation: ois_rate_helper.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/ois_rate_helper.pxd`
- **Size:** 175 bytes (8 lines)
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
from .rate_helpers cimport RelativeDateRateHelper, RateHelper

cdef class OISRateHelper(RelativeDateRateHelper):
    pass

cdef class DatedOISRateHelper(RateHelper):
    pass

```

## Detailed Analysis

### Classes Defined

- `OISRateHelper`
- `DatedOISRateHelper`

## Keywords Extracted

3 keywords identified (see `ois_rate_helper.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.rate_helpers`
- `RelativeDateRateHelper`

---
*Generated: 2025-11-18 08:04:21*
