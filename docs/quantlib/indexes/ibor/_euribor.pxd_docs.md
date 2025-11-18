# Documentation: _euribor.pxd

## File Metadata

- **Path:** `quantlib/indexes/ibor/_euribor.pxd`
- **Size:** 585 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 4
- Lines of code: 17

## Source Code

```cython
from quantlib.handle cimport Handle
cimport quantlib.termstructures._yield_term_structure as _yts
from quantlib.indexes._ibor_index cimport IborIndex
from quantlib.time._period cimport Period

cdef extern from 'ql/indexes/ibor/euribor.hpp' namespace 'QuantLib':

    cdef cppclass Euribor(IborIndex):
        Euribor(  Period& tenor,
                  Handle[_yts.YieldTermStructure]& h) except +

    cdef cppclass Euribor6M(Euribor):
        Euribor6M(Handle[_yts.YieldTermStructure]& yc)

    cdef cppclass Euribor3M(Euribor):
        Euribor3M(Handle[_yts.YieldTermStructure]& yc)

```

## Detailed Analysis

### Classes Defined

- `Euribor`
- `Euribor6M`
- `Euribor3M`

## Keywords Extracted

5 keywords identified (see `_euribor.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `IborIndex`
- `Period`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._period`

---
*Generated: 2025-11-18 08:04:21*
