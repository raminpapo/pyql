# Documentation: spreaded_swaption_vol.pyx

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/spreaded_swaption_vol.pyx`
- **Size:** 556 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 14

## Source Code

```cython
from quantlib.quote cimport Quote
from quantlib.handle cimport Handle, shared_ptr, make_shared
from . cimport _swaption_vol_structure as _svs
from ..._vol_term_structure cimport VolatilityTermStructure

cdef class SpreadedSwaptionVolatility(SwaptionVolatilityStructure):
    def __init__(self, vs not None,
                 Quote spread not None):

        self._derived_ptr = make_shared[_ssv.SpreadedSwaptionVolatility](
            SwaptionVolatilityStructure.swaption_vol_handle(vs), spread.handle()
        )
        self._thisptr = self._derived_ptr

```

## Detailed Analysis

### Classes Defined

- `SpreadedSwaptionVolatility`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `spreaded_swaption_vol.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..._vol_term_structure`
- `Handle`
- `Quote`
- `VolatilityTermStructure`
- `_swaption_vol_structure`
- `quantlib.handle`
- `quantlib.quote`

---
*Generated: 2025-11-18 08:04:21*
