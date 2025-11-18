# Documentation: bates_model.pxd

## File Metadata

- **Path:** `quantlib/models/equity/bates_model.pxd`
- **Size:** 674 bytes (25 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 4
- Functions/Methods: 4
- Lines of code: 25

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""
cimport quantlib.models.equity._bates_model as _bm

from quantlib.handle cimport shared_ptr
from quantlib.models.equity.heston_model cimport HestonModel

cdef class BatesModel(HestonModel):
    pass

cdef class BatesDetJumpModel(BatesModel):
    pass

cdef class BatesDoubleExpModel(HestonModel):
    pass

cdef class BatesDoubleExpDetJumpModel(BatesDoubleExpModel):
    pass

```

## Detailed Analysis

### Classes Defined

- `BatesModel`
- `BatesDetJumpModel`
- `BatesDoubleExpModel`
- `BatesDoubleExpDetJumpModel`

## Keywords Extracted

13 keywords identified (see `bates_model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `HestonModel`
- `quantlib.handle`
- `quantlib.models.equity._bates_model`
- `quantlib.models.equity.heston_model`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
