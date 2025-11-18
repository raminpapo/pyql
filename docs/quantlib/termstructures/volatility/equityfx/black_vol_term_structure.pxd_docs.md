# Documentation: black_vol_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/black_vol_term_structure.pxd`
- **Size:** 392 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 4
- Lines of code: 15

## Source Code

```cython
from . cimport _black_vol_term_structure as _bvts
from quantlib.termstructures.vol_term_structure cimport VolatilityTermStructure


cdef class BlackVolTermStructure(VolatilityTermStructure):

    cdef _bvts.BlackVolTermStructure* get_bvts(self)


cdef class BlackVolatilityTermStructure(BlackVolTermStructure):
    pass

cdef class BlackVarianceTermStructure(BlackVolTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `BlackVolTermStructure`
- `BlackVolatilityTermStructure`
- `BlackVarianceTermStructure`

## Keywords Extracted

5 keywords identified (see `black_vol_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `VolatilityTermStructure`
- `_black_vol_term_structure`
- `quantlib.termstructures.vol_term_structure`

---
*Generated: 2025-11-18 08:04:21*
