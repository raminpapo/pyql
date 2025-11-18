# Documentation: swaption_constant_vol.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/swaption_constant_vol.pxd`
- **Size:** 143 bytes (5 lines)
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
from .swaption_vol_structure cimport SwaptionVolatilityStructure

cdef class ConstantSwaptionVolatility(SwaptionVolatilityStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `ConstantSwaptionVolatility`

## Keywords Extracted

2 keywords identified (see `swaption_constant_vol.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.swaption_vol_structure`
- `SwaptionVolatilityStructure`

---
*Generated: 2025-11-18 08:04:21*
