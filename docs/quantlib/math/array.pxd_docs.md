# Documentation: array.pxd

## File Metadata

- **Path:** `quantlib/math/array.pxd`
- **Size:** 384 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2014, Enthought Inc
 Copyright (C) 2014, Patrick Henaff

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
 Copyright (C) 2014, Enthought Inc
 Copyright (C) 2014, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

cimport quantlib.math._array as _arr

cdef class Array:
    cdef _arr.Array _thisptr

```

## Detailed Analysis

### Classes Defined

- `Array`

## Keywords Extracted

11 keywords identified (see `array.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.math._array`

---
*Generated: 2025-11-18 08:04:21*
