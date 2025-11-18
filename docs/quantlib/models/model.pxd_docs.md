# Documentation: model.pxd

## File Metadata

- **Path:** `quantlib/models/model.pxd`
- **Size:** 587 bytes (25 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 4
- Functions/Methods: 5
- Lines of code: 25

## Source Code

```cython
"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from . cimport _model as _mo
from quantlib.handle cimport shared_ptr


cdef class CalibratedModel:
    cdef shared_ptr[_mo.CalibratedModel] _thisptr

cdef class AffineModel:
    pass

cdef class TermStructureConsistentModel:
    pass

cdef class ShortRateModel(CalibratedModel):
    pass

```

## Detailed Analysis

### Classes Defined

- `CalibratedModel`
- `AffineModel`
- `TermStructureConsistentModel`
- `ShortRateModel`

## Keywords Extracted

14 keywords identified (see `model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_model`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
