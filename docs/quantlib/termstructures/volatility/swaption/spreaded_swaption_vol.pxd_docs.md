# Documentation: spreaded_swaption_vol.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/spreaded_swaption_vol.pxd`
- **Size:** 229 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 7

## Source Code

```cython
from . cimport _spreaded_swaption_vol as _ssv
from .swaption_vol_structure cimport SwaptionVolatilityStructure
from quantlib.handle cimport shared_ptr

cdef class SpreadedSwaptionVolatility(SwaptionVolatilityStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `SpreadedSwaptionVolatility`

## Keywords Extracted

2 keywords identified (see `spreaded_swaption_vol.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.swaption_vol_structure`
- `SwaptionVolatilityStructure`
- `_spreaded_swaption_vol`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
