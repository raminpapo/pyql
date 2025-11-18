# Documentation: _ukrpi.pxd

## File Metadata

- **Path:** `quantlib/indexes/inflation/_ukrpi.pxd`
- **Size:** 361 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from .._inflation_index cimport ZeroInflationIndex
from quantlib.handle cimport Handle
from quantlib.termstructures._inflation_term_structure cimport ZeroInflationTermStructure

cdef extern from 'ql/indexes/inflation/ukrpi.hpp' namespace 'QuantLib' nogil:
    cdef cppclass UKRPI(ZeroInflationIndex):
        UKRPI(const Handle[ZeroInflationTermStructure]& ts)

```

## Detailed Analysis

### Classes Defined

- `UKRPI`

## Keywords Extracted

3 keywords identified (see `_ukrpi.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._inflation_index`
- `Handle`
- `ZeroInflationIndex`
- `ZeroInflationTermStructure`
- `quantlib.handle`
- `quantlib.termstructures._inflation_term_structure`

---
*Generated: 2025-11-18 08:04:21*
