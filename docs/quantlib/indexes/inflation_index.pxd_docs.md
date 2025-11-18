# Documentation: inflation_index.pxd

## File Metadata

- **Path:** `quantlib/indexes/inflation_index.pxd`
- **Size:** 439 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 6
- Lines of code: 20

## Source Code

```cython
from quantlib.index cimport Index

cdef extern from "ql/indexes/inflationindex.hpp" namespace "QuantLib::CPI" nogil:
    cpdef enum InterpolationType "QuantLib::CPI::InterpolationType":
        AsIndex
        Flat
        Linear

cdef class InflationIndex(Index):
    pass

cdef class ZeroInflationIndex(InflationIndex):
    pass

cdef class AUCPI(ZeroInflationIndex):
    pass

cdef class YoYInflationIndex(ZeroInflationIndex):
    pass

```

## Detailed Analysis

### Classes Defined

- `InflationIndex`
- `ZeroInflationIndex`
- `AUCPI`
- `YoYInflationIndex`

## Keywords Extracted

8 keywords identified (see `inflation_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Index`
- `quantlib.index`

---
*Generated: 2025-11-18 08:04:21*
