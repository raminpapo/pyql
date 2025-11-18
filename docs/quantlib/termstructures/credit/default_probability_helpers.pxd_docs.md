# Documentation: default_probability_helpers.pxd

## File Metadata

- **Path:** `quantlib/termstructures/credit/default_probability_helpers.pxd`
- **Size:** 356 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 5
- Lines of code: 15

## Source Code

```cython
from quantlib.handle cimport shared_ptr
cimport quantlib.termstructures.credit._credit_helpers as _ci

cdef class DefaultProbabilityHelper:
    cdef shared_ptr[_ci.DefaultProbabilityHelper] _thisptr

cdef class CdsHelper(DefaultProbabilityHelper):
    pass

cdef class SpreadCdsHelper(CdsHelper):
    pass

cdef class UpfrontCdsHelper(CdsHelper):
    pass

```

## Detailed Analysis

### Classes Defined

- `DefaultProbabilityHelper`
- `CdsHelper`
- `SpreadCdsHelper`
- `UpfrontCdsHelper`

## Keywords Extracted

6 keywords identified (see `default_probability_helpers.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.handle`
- `quantlib.termstructures.credit._credit_helpers`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
