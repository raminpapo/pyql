# Documentation: swaption_helper.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/calibrationhelpers/swaption_helper.pxd`
- **Size:** 471 bytes (15 lines)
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
- Functions/Methods: 1
- Lines of code: 15

## Source Code

```cython
"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.handle cimport shared_ptr
from quantlib.models.calibration_helper cimport BlackCalibrationHelper

cdef class SwaptionHelper(BlackCalibrationHelper):
    pass

```

## Detailed Analysis

### Classes Defined

- `SwaptionHelper`

## Keywords Extracted

10 keywords identified (see `swaption_helper.pxd_kw.md`)

## Related Files

**Imported modules:**

- `BlackCalibrationHelper`
- `quantlib.handle`
- `quantlib.models.calibration_helper`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
