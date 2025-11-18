# Documentation: _usdlibor.pxd

## File Metadata

- **Path:** `quantlib/indexes/ibor/_usdlibor.pxd`
- **Size:** 390 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 13

## Source Code

```cython
from quantlib.handle cimport Handle
cimport quantlib.termstructures._yield_term_structure as _yts
from quantlib.indexes.ibor._libor cimport Libor
from quantlib.time._period cimport Period


cdef extern from 'ql/indexes/ibor/usdlibor.hpp' namespace 'QuantLib':

    cdef cppclass USDLibor(Libor):
        USDLibor(Period& tenor,
                Handle[_yts.YieldTermStructure]& h) except +


```

## Detailed Analysis

### Classes Defined

- `USDLibor`

## Keywords Extracted

3 keywords identified (see `_usdlibor.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `Libor`
- `Period`
- `quantlib.handle`
- `quantlib.indexes.ibor._libor`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._period`

---
*Generated: 2025-11-18 08:04:21*
