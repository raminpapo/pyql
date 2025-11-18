# Documentation: swaption_vol_matrix.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/swaption_vol_matrix.pxd`
- **Size:** 182 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 6

## Source Code

```cython
from .swaption_vol_discrete cimport SwaptionVolatilityDiscrete
from . cimport _swaption_vol_matrix as _svm

cdef class SwaptionVolatilityMatrix(SwaptionVolatilityDiscrete):
    pass

```

## Detailed Analysis

### Classes Defined

- `SwaptionVolatilityMatrix`

## Keywords Extracted

2 keywords identified (see `swaption_vol_matrix.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.swaption_vol_discrete`
- `SwaptionVolatilityDiscrete`
- `_swaption_vol_matrix`

---
*Generated: 2025-11-18 08:04:21*
