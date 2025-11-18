# Documentation: swaption_vol_discrete.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/swaption_vol_discrete.pxd`
- **Size:** 189 bytes (6 lines)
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
from . cimport _swaption_vol_discrete as _svd
from .swaption_vol_structure cimport SwaptionVolatilityStructure

cdef class SwaptionVolatilityDiscrete(SwaptionVolatilityStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `SwaptionVolatilityDiscrete`

## Keywords Extracted

2 keywords identified (see `swaption_vol_discrete.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.swaption_vol_structure`
- `SwaptionVolatilityStructure`
- `_swaption_vol_discrete`

---
*Generated: 2025-11-18 08:04:21*
