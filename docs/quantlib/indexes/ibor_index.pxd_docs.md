# Documentation: ibor_index.pxd

## File Metadata

- **Path:** `quantlib/indexes/ibor_index.pxd`
- **Size:** 467 bytes (18 lines)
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
- Classes: 2
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.indexes.interest_rate_index cimport InterestRateIndex

cdef class IborIndex(InterestRateIndex):
    pass


cdef class OvernightIndex(IborIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `IborIndex`
- `OvernightIndex`

## Keywords Extracted

11 keywords identified (see `ibor_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `InterestRateIndex`
- `quantlib.indexes.interest_rate_index`

---
*Generated: 2025-11-18 08:04:21*
