# Documentation: zero_spreaded_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/zero_spreaded_term_structure.pxd`
- **Size:** 122 bytes (4 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 4

## Source Code

```cython
from ..yield_term_structure cimport YieldTermStructure
cdef class ZeroSpreadedTermStructure(YieldTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `ZeroSpreadedTermStructure`

## Keywords Extracted

2 keywords identified (see `zero_spreaded_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..yield_term_structure`
- `YieldTermStructure`

---
*Generated: 2025-11-18 08:04:21*
