# Documentation: region.pxd

## File Metadata

- **Path:** `quantlib/indexes/region.pxd`
- **Size:** 376 bytes (14 lines)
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
- Classes: 1
- Functions/Methods: 2
- Lines of code: 14

## Source Code

```cython
"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from . cimport _region

cdef class Region:
    cdef _region.Region *_thisptr

```

## Detailed Analysis

### Classes Defined

- `Region`

## Keywords Extracted

11 keywords identified (see `region.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_region`

---
*Generated: 2025-11-18 08:04:21*
