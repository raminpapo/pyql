# Documentation: hullwhite.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/hullwhite.pxd`
- **Size:** 370 bytes (14 lines)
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
- Lines of code: 14

## Source Code

```cython
"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from .vasicek cimport Vasicek

cdef class HullWhite(Vasicek):
    pass

```

## Detailed Analysis

### Classes Defined

- `HullWhite`

## Keywords Extracted

10 keywords identified (see `hullwhite.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.vasicek`
- `Vasicek`

---
*Generated: 2025-11-18 08:04:21*
