# Documentation: _hestonhwcorrelationconstraint.pxd

## File Metadata

- **Path:** `quantlib/math/_hestonhwcorrelationconstraint.pxd`
- **Size:** 551 bytes (18 lines)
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
- Classes: 0
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../types.pxi'

cimport quantlib.math._optimization as _opt
from quantlib.handle cimport shared_ptr

cdef extern from "constraint_support_code.hpp" namespace "QuantLib":
    cdef shared_ptr[_opt.Constraint] constraint_factory(Real x) except +


```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

10 keywords identified (see `_hestonhwcorrelationconstraint.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.handle`
- `quantlib.math._optimization`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
