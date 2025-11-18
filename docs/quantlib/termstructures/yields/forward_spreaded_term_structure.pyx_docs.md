# Documentation: forward_spreaded_term_structure.pyx

## File Metadata

- **Path:** `quantlib/termstructures/yields/forward_spreaded_term_structure.pyx`
- **Size:** 631 bytes (21 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """
        Constructor Inputs:
           1. YieldTermStructure
           2. Quote

    """

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 21

## Source Code

```cython
cimport quantlib.termstructures.yields._forward_spreaded_term_structure as _fsts

from quantlib.termstructures.yield_term_structure cimport YieldTermStructure, HandleYieldTermStructure
from quantlib.quote cimport Quote

cdef class ForwardSpreadedTermStructure(YieldTermStructure):
    """
        Constructor Inputs:
           1. YieldTermStructure
           2. Quote

    """
    def __init__(self, HandleYieldTermStructure yts not None, Quote spread not None):

        self._thisptr.reset(
            new _fsts.ForwardSpreadedTermStructure(
                yts.handle,
                spread.handle()
            )
        )

```

## Detailed Analysis

### Classes Defined

- `ForwardSpreadedTermStructure`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `forward_spreaded_term_structure.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Quote`
- `YieldTermStructure`
- `quantlib.quote`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.termstructures.yields._forward_spreaded_term_structure`

---
*Generated: 2025-11-18 08:04:21*
