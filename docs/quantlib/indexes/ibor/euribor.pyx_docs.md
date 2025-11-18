# Documentation: euribor.pyx

## File Metadata

- **Path:** `quantlib/indexes/ibor/euribor.pyx`
- **Size:** 1,290 bytes (41 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 3
- Functions/Methods: 6
- Lines of code: 41

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.handle cimport Handle, shared_ptr

from cython.operator cimport dereference as deref
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from . cimport _euribor as _eu
cimport quantlib._index as _in
from quantlib.time.date cimport Period


cdef class Euribor(IborIndex):
    def __init__(self, Period tenor not None, HandleYieldTermStructure ts=HandleYieldTermStructure()):

        self._thisptr = shared_ptr[_in.Index](
            new _eu.Euribor(
                deref(tenor._thisptr), ts.handle
            )
        )

cdef class Euribor3M(Euribor):
    def __init__(self, HandleYieldTermStructure ts=HandleYieldTermStructure()):

        self._thisptr = shared_ptr[_in.Index](
            new _eu.Euribor3M(ts.handle)
        )

cdef class Euribor6M(Euribor):
    def __init__(self, HandleYieldTermStructure ts=HandleYieldTermStructure()):

        self._thisptr = shared_ptr[_in.Index](
            new _eu.Euribor6M(ts.handle)
        )

```

## Detailed Analysis

### Classes Defined

- `Euribor`
- `Euribor3M`
- `Euribor6M`

### Functions/Methods

- `__init__()`
- `__init__()`
- `__init__()`

## Keywords Extracted

13 keywords identified (see `euribor.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `HandleYieldTermStructure`
- `Period`
- `_euribor`
- `cython.operator`
- `dereference`
- `quantlib._index`
- `quantlib.handle`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.time.date`

---
*Generated: 2025-11-18 08:04:21*
