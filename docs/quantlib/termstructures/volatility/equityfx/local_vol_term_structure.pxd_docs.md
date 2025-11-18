# Documentation: local_vol_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/local_vol_term_structure.pxd`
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
from ...vol_term_structure cimport VolatilityTermStructure

cdef class LocalVolTermStructure(VolatilityTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `LocalVolTermStructure`

## Keywords Extracted

2 keywords identified (see `local_vol_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `...vol_term_structure`
- `VolatilityTermStructure`

---
*Generated: 2025-11-18 08:04:21*
