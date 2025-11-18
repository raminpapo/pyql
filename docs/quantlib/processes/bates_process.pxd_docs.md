# Documentation: bates_process.pxd

## File Metadata

- **Path:** `quantlib/processes/bates_process.pxd`
- **Size:** 392 bytes (14 lines)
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
- Classes: 1
- Functions/Methods: 1
- Lines of code: 14

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from .heston_process cimport HestonProcess

cdef class BatesProcess(HestonProcess):
    pass

```

## Detailed Analysis

### Classes Defined

- `BatesProcess`

## Keywords Extracted

10 keywords identified (see `bates_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.heston_process`
- `HestonProcess`

---
*Generated: 2025-11-18 08:04:21*
