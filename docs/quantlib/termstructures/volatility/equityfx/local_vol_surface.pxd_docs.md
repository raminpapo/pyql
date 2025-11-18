# Documentation: local_vol_surface.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/local_vol_surface.pxd`
- **Size:** 122 bytes (5 lines)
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
from .local_vol_term_structure cimport LocalVolTermStructure

cdef class LocalVolSurface(LocalVolTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `LocalVolSurface`

## Keywords Extracted

2 keywords identified (see `local_vol_surface.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.local_vol_term_structure`
- `LocalVolTermStructure`

---
*Generated: 2025-11-18 08:04:21*
