# Documentation: swaption_vol_cube.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/swaption_vol_cube.pxd`
- **Size:** 136 bytes (5 lines)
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
from .swaption_vol_discrete cimport SwaptionVolatilityDiscrete

cdef class SwaptionVolatilityCube(SwaptionVolatilityDiscrete):
    pass

```

## Detailed Analysis

### Classes Defined

- `SwaptionVolatilityCube`

## Keywords Extracted

2 keywords identified (see `swaption_vol_cube.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.swaption_vol_discrete`
- `SwaptionVolatilityDiscrete`

---
*Generated: 2025-11-18 08:04:21*
