# Documentation: index.pxd

## File Metadata

- **Path:** `quantlib/index.pxd`
- **Size:** 429 bytes (15 lines)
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
- Functions/Methods: 2
- Lines of code: 15

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

cimport quantlib._index as _in
from quantlib.handle cimport shared_ptr

cdef class Index:
    cdef shared_ptr[_in.Index] _thisptr

```

## Detailed Analysis

### Classes Defined

- `Index`

## Keywords Extracted

11 keywords identified (see `index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib._index`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
