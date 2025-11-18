# Documentation: implied_term_structure.pyx

## File Metadata

- **Path:** `quantlib/termstructures/yields/implied_term_structure.pyx`
- **Size:** 470 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 12

## Source Code

```cython
cimport quantlib.termstructures.yields._implied_term_structure as _its
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.time.date cimport Date

cdef class ImpliedTermStructure(YieldTermStructure):
    def __init__(self, HandleYieldTermStructure h not None,
                 Date reference_date not None):

        self._thisptr.reset(
            new _its.ImpliedTermStructure(h.handle, reference_date._thisptr)
        )

```

## Detailed Analysis

### Classes Defined

- `ImpliedTermStructure`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `implied_term_structure.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `HandleYieldTermStructure`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.termstructures.yields._implied_term_structure`
- `quantlib.time.date`

---
*Generated: 2025-11-18 08:04:21*
