# Documentation: _implied_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_implied_term_structure.pxd`
- **Size:** 401 bytes (9 lines)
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
from quantlib.time._date cimport Date
from .._yield_term_structure cimport YieldTermStructure

cdef extern from 'ql/termstructures/yield/impliedtermstructure.hpp' namespace 'QuantLib':
    cdef cppclass ImpliedTermStructure(YieldTermStructure):
        ImpliedTermStructure(const Handle[YieldTermStructure]&,
                             const Date& referenceDate)

```

## Detailed Analysis

### Classes Defined

- `ImpliedTermStructure`

## Keywords Extracted

3 keywords identified (see `_implied_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._yield_term_structure`
- `Date`
- `Handle`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.time._date`

---
*Generated: 2025-11-18 08:04:21*
