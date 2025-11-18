# Documentation: vol_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/vol_term_structure.pxd`
- **Size:** 486 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 6
- Lines of code: 13

## Source Code

```cython
from libcpp cimport bool as cbool
from quantlib.handle cimport Handle, RelinkableHandle, shared_ptr
from . cimport _vol_term_structure as _vts

cdef class VolatilityTermStructure:
    cdef shared_ptr[_vts.VolatilityTermStructure] _thisptr
    cdef _vts.VolatilityTermStructure* as_ptr(self) nogil
    @staticmethod
    cdef Handle[_vts.VolatilityTermStructure] handle(object vol)

cdef class HandleVolatilityTermStructure:
    cdef RelinkableHandle[_vts.VolatilityTermStructure] handle

```

## Detailed Analysis

### Classes Defined

- `VolatilityTermStructure`
- `HandleVolatilityTermStructure`

## Keywords Extracted

7 keywords identified (see `vol_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `_vol_term_structure`
- `bool`
- `libcpp`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
