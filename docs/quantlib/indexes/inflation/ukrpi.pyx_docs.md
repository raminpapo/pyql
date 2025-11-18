# Documentation: ukrpi.pyx

## File Metadata

- **Path:** `quantlib/indexes/inflation/ukrpi.pyx`
- **Size:** 364 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```cython
from . cimport _ukrpi

from quantlib.indexes.inflation_index cimport ZeroInflationIndex
from quantlib.termstructures.inflation_term_structure \
    cimport ZeroInflationTermStructure

cdef class UKRPI(ZeroInflationIndex):
    def __init__(self, ZeroInflationTermStructure ts=ZeroInflationTermStructure()):
        self._thisptr.reset(new _ukrpi.UKRPI(ts._handle))

```

## Detailed Analysis

### Classes Defined

- `UKRPI`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `ukrpi.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `ZeroInflationIndex`
- `ZeroInflationTermStructure`
- `_ukrpi`
- `quantlib.indexes.inflation_index`
- `quantlib.termstructures.inflation_term_structure`

---
*Generated: 2025-11-18 08:04:21*
