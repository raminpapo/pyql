# Documentation: twofactor_model.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/twofactor_model.pxd`
- **Size:** 281 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 10

## Source Code

```cython
from quantlib.models.model cimport ShortRateModel
from quantlib.handle cimport shared_ptr
from . cimport _twofactor_model as _tfm

cdef class ShortRateDynamics:
    cdef shared_ptr[_tfm.TwoFactorModel.ShortRateDynamics] _thisptr

cdef class TwoFactorModel(ShortRateModel):
   pass

```

## Detailed Analysis

### Classes Defined

- `ShortRateDynamics`
- `TwoFactorModel`

## Keywords Extracted

4 keywords identified (see `twofactor_model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `ShortRateModel`
- `_twofactor_model`
- `quantlib.handle`
- `quantlib.models.model`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
