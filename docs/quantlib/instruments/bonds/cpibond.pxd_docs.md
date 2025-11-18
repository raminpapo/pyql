# Documentation: cpibond.pxd

## File Metadata

- **Path:** `quantlib/instruments/bonds/cpibond.pxd`
- **Size:** 213 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 11

## Source Code

```cython
from ..bond cimport Bond

cdef extern from 'ql/cashflows/cpicoupon.hpp' namespace 'QuantLib::CPI':
    cpdef enum InterpolationType:
        AsIndex
        Flat
        Linear

cdef class CPIBond(Bond):
    pass

```

## Detailed Analysis

### Classes Defined

- `CPIBond`

## Keywords Extracted

5 keywords identified (see `cpibond.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..bond`
- `Bond`

---
*Generated: 2025-11-18 08:04:21*
