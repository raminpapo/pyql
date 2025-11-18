# Documentation: calibration_helper.pxd

## File Metadata

- **Path:** `quantlib/models/calibration_helper.pxd`
- **Size:** 682 bytes (21 lines)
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
- Classes: 1
- Functions/Methods: 4
- Lines of code: 21

## Source Code

```cython
"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from . cimport _calibration_helper as _ch
from quantlib.handle cimport shared_ptr

cpdef enum CalibrationErrorType:
    RelativePriceError = _ch.RelativePriceError
    PriceError = _ch.PriceError
    ImpliedVolError = _ch.ImpliedVolError

cdef class BlackCalibrationHelper:
    cdef shared_ptr[_ch.CalibrationHelper] _thisptr
    cdef inline _ch.BlackCalibrationHelper* as_ptr(self)

```

## Detailed Analysis

### Classes Defined

- `BlackCalibrationHelper`

## Keywords Extracted

13 keywords identified (see `calibration_helper.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_calibration_helper`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
