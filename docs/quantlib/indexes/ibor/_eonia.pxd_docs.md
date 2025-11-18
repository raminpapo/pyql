# Documentation: _eonia.pxd

## File Metadata

- **Path:** `quantlib/indexes/ibor/_eonia.pxd`
- **Size:** 335 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from quantlib.handle cimport Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.indexes._ibor_index cimport OvernightIndex

cdef extern from 'ql/indexes/ibor/eonia.hpp' namespace 'QuantLib':

    cdef cppclass Eonia(OvernightIndex):
        Eonia(Handle[YieldTermStructure]& h) except +

```

## Detailed Analysis

### Classes Defined

- `Eonia`

## Keywords Extracted

3 keywords identified (see `_eonia.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `OvernightIndex`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.termstructures._yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
