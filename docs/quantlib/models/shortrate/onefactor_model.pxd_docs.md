# Documentation: onefactor_model.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactor_model.pxd`
- **Size:** 639 bytes (21 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 4
- Lines of code: 21

## Source Code

```cython
#
# Copyright (C) 2015, Enthought Inc
# Copyright (C) 2015, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

from quantlib.models.model cimport ShortRateModel
from quantlib.handle cimport shared_ptr
from . cimport _onefactor_model as _ofm

cdef class ShortRateDynamics:
    cdef shared_ptr[_ofm.OneFactorModel.ShortRateDynamics] _thisptr

cdef class OneFactorModel(ShortRateModel):
   pass

cdef class OneFactorAffineModel(OneFactorModel):
    pass

```

## Detailed Analysis

### Classes Defined

- `ShortRateDynamics`
- `OneFactorModel`
- `OneFactorAffineModel`

## Keywords Extracted

13 keywords identified (see `onefactor_model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `ShortRateModel`
- `_onefactor_model`
- `quantlib.handle`
- `quantlib.models.model`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
