# Documentation: _helpers.pxd

## File Metadata

- **Path:** `quantlib/termstructures/_helpers.pxd`
- **Size:** 951 bytes (30 lines)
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
- Functions/Methods: 3
- Lines of code: 30

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../types.pxi'

from quantlib.handle cimport Handle
from quantlib._quote cimport Quote
from quantlib.time._date cimport Date

cdef extern from 'ql/termstructures/bootstraphelper.hpp' namespace 'QuantLib' nogil:
    cdef cppclass BootstrapHelper[T]:
        BootstrapHelper(Handle[Quote]& quote)
        BootstrapHelper(Real quote)
        Handle[Quote] quote()
        Real impliedQuote() except +
        Date earliestDate() except +
        Date maturityDate() except +
        Date latestDate() except +
        void update()
        void setTermStructure(T*)

    cdef cppclass RelativeDateBootstrapHelper[T](BootstrapHelper):
        pass

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

12 keywords identified (see `_helpers.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `Handle`
- `Quote`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.time._date`

---
*Generated: 2025-11-18 08:04:21*
