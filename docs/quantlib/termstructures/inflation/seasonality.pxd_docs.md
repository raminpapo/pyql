# Documentation: seasonality.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/seasonality.pxd`
- **Size:** 511 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 18

## Source Code

```cython
"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from . cimport _seasonality as _se
from quantlib.handle cimport shared_ptr

cdef class Seasonality:
    cdef shared_ptr[_se.Seasonality] _thisptr

cdef class MultiplicativePriceSeasonality(Seasonality):
    pass

```

## Detailed Analysis

### Classes Defined

- `Seasonality`
- `MultiplicativePriceSeasonality`

## Keywords Extracted

12 keywords identified (see `seasonality.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_seasonality`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
