# Documentation: sofr.pyx

## File Metadata

- **Path:** `quantlib/indexes/ibor/sofr.pyx`
- **Size:** 313 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from . cimport _sofr as _sfr
from ... cimport _index as _in

cdef class Sofr(OvernightIndex):
    def __init__(self, HandleYieldTermStructure yts=HandleYieldTermStructure()):
        self._thisptr.reset(new _sfr.Sofr(yts.handle))

```

## Detailed Analysis

### Classes Defined

- `Sofr`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `sofr.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `...`
- `HandleYieldTermStructure`
- `_index`
- `_sofr`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
