# Documentation: heston_model.pxd

## File Metadata

- **Path:** `quantlib/models/equity/heston_model.pxd`
- **Size:** 581 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 19

## Source Code

```cython
# Copyright (C) 2011, Enthought Inc
# Copyright (C) 2011, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

from . cimport _heston_model as _hm

from quantlib.handle cimport shared_ptr
from quantlib.models.calibration_helper cimport BlackCalibrationHelper


cdef class HestonModelHelper(BlackCalibrationHelper):
    pass

cdef class HestonModel:
    cdef shared_ptr[_hm.HestonModel] _thisptr

```

## Detailed Analysis

### Classes Defined

- `HestonModelHelper`
- `HestonModel`

## Keywords Extracted

12 keywords identified (see `heston_model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `BlackCalibrationHelper`
- `_heston_model`
- `quantlib.handle`
- `quantlib.models.calibration_helper`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
