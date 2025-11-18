# Documentation: libor.pxd

## File Metadata

- **Path:** `quantlib/indexes/ibor/libor.pxd`
- **Size:** 389 bytes (14 lines)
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

from quantlib.indexes.ibor_index cimport IborIndex

cdef class Libor(IborIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `Libor`

## Keywords Extracted

10 keywords identified (see `libor.pxd_kw.md`)

## Related Files

**Imported modules:**

- `IborIndex`
- `quantlib.indexes.ibor_index`

---
*Generated: 2025-11-18 08:04:21*
