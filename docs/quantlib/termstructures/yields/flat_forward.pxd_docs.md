# Documentation: flat_forward.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/flat_forward.pxd`
- **Size:** 430 bytes (14 lines)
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

from quantlib.termstructures.yield_term_structure cimport YieldTermStructure

cdef class FlatForward(YieldTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `FlatForward`

## Keywords Extracted

10 keywords identified (see `flat_forward.pxd_kw.md`)

## Related Files

**Imported modules:**

- `YieldTermStructure`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
