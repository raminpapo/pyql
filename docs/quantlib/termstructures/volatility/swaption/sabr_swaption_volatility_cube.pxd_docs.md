# Documentation: sabr_swaption_volatility_cube.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/sabr_swaption_volatility_cube.pxd`
- **Size:** 128 bytes (5 lines)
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
from .swaption_vol_cube cimport SwaptionVolatilityCube

cdef class SabrSwaptionVolatilityCube(SwaptionVolatilityCube):
    pass

```

## Detailed Analysis

### Classes Defined

- `SabrSwaptionVolatilityCube`

## Keywords Extracted

2 keywords identified (see `sabr_swaption_volatility_cube.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.swaption_vol_cube`
- `SwaptionVolatilityCube`

---
*Generated: 2025-11-18 08:04:21*
