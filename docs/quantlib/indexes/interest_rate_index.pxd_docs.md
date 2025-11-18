# Documentation: interest_rate_index.pxd

## File Metadata

- **Path:** `quantlib/indexes/interest_rate_index.pxd`
- **Size:** 385 bytes (15 lines)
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

from quantlib.index cimport Index

cdef class InterestRateIndex(Index):
    pass
    

```

## Detailed Analysis

### Classes Defined

- `InterestRateIndex`

## Keywords Extracted

10 keywords identified (see `interest_rate_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Index`
- `quantlib.index`

---
*Generated: 2025-11-18 08:04:21*
