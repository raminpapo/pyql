# Documentation: vasicek.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/vasicek.pxd`
- **Size:** 208 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 8

## Source Code

```cython
from . cimport _vasicek as _va
from quantlib.handle cimport Handle, shared_ptr

from quantlib.models.shortrate.onefactor_model cimport OneFactorAffineModel

cdef class Vasicek(OneFactorAffineModel):
    pass

```

## Detailed Analysis

### Classes Defined

- `Vasicek`

## Keywords Extracted

2 keywords identified (see `vasicek.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `OneFactorAffineModel`
- `_vasicek`
- `quantlib.handle`
- `quantlib.models.shortrate.onefactor_model`

---
*Generated: 2025-11-18 08:04:21*
