# Documentation: _array.pxd

## File Metadata

- **Path:** `quantlib/math/_array.pxd`
- **Size:** 630 bytes (21 lines)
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
- Functions/Methods: 2
- Lines of code: 21

## Source Code

```cython
"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.types cimport Real, Size

cdef extern from 'ql/math/array.hpp' namespace 'QuantLib':
    cdef cppclass Array:
        Array()
        Array(size_t size)
        Array(size_t size, double value)
        Real& at(Size i) except +IndexError
        Size size()
        Real& operator[](Size)
        const Real* begin()

```

## Detailed Analysis

### Classes Defined

- `Array`

## Keywords Extracted

11 keywords identified (see `_array.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
