# Documentation: implied_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/implied_term_structure.pxd`
- **Size:** 118 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from ..yield_term_structure cimport YieldTermStructure

cdef class ImpliedTermStructure(YieldTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `ImpliedTermStructure`

## Keywords Extracted

2 keywords identified (see `implied_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..yield_term_structure`
- `YieldTermStructure`

---
*Generated: 2025-11-18 08:04:21*
