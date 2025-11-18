# Documentation: bond.pxd

## File Metadata

- **Path:** `quantlib/instruments/bond.pxd`
- **Size:** 321 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 6
- Lines of code: 14

## Source Code

```cython
from quantlib.instrument cimport Instrument
from . cimport _bond

cdef extern from "ql/instruments/bond.hpp" namespace "QuantLib::Bond::Price" nogil:
    cpdef enum Type:
        Dirty
        Clean

cdef class Price:
    cdef _bond.Bond.Price _this

cdef class Bond(Instrument):
    cdef inline _bond.Bond* as_ptr(self)

```

## Detailed Analysis

### Classes Defined

- `Price`
- `Bond`

## Keywords Extracted

7 keywords identified (see `bond.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Instrument`
- `_bond`
- `quantlib.instrument`

---
*Generated: 2025-11-18 08:04:21*
