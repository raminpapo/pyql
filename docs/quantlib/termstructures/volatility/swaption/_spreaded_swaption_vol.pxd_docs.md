# Documentation: _spreaded_swaption_vol.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/_spreaded_swaption_vol.pxd`
- **Size:** 461 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from ._swaption_vol_structure cimport SwaptionVolatilityStructure
from quantlib.handle cimport Handle
from quantlib._quote cimport Quote

cdef extern from 'ql/termstructures/volatility/swaption/spreadedswaptionvol.hpp' namespace 'QuantLib':
    cdef cppclass SpreadedSwaptionVolatility(SwaptionVolatilityStructure):
         SpreadedSwaptionVolatility(const Handle[SwaptionVolatilityStructure]&,
                                    const Handle[Quote]& spread)

```

## Detailed Analysis

### Classes Defined

- `SpreadedSwaptionVolatility`

## Keywords Extracted

3 keywords identified (see `_spreaded_swaption_vol.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._swaption_vol_structure`
- `Handle`
- `Quote`
- `SwaptionVolatilityStructure`
- `quantlib._quote`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
