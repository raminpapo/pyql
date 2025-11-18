# Documentation: swaption_vol_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/swaption/swaption_vol_structure.pxd`
- **Size:** 614 bytes (14 lines)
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
from libcpp cimport bool
from quantlib.handle cimport shared_ptr, Handle, RelinkableHandle
from ...vol_term_structure cimport VolatilityTermStructure
from . cimport _swaption_vol_structure as _svs

cdef class SwaptionVolatilityStructure(VolatilityTermStructure):
    cdef shared_ptr[_svs.SwaptionVolatilityStructure] _derived_ptr
    cdef inline _svs.SwaptionVolatilityStructure* get_svs(self) nogil
    @staticmethod
    cdef Handle[_svs.SwaptionVolatilityStructure] swaption_vol_handle(object vol)

cdef class HandleSwaptionVolatilityStructure:
    cdef RelinkableHandle[_svs.SwaptionVolatilityStructure] handle

```

## Detailed Analysis

### Classes Defined

- `SwaptionVolatilityStructure`
- `HandleSwaptionVolatilityStructure`

## Keywords Extracted

7 keywords identified (see `swaption_vol_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `...vol_term_structure`
- `VolatilityTermStructure`
- `_swaption_vol_structure`
- `bool`
- `libcpp`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
