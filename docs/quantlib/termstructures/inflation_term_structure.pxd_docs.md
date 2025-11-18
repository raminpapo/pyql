# Documentation: inflation_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation_term_structure.pxd`
- **Size:** 510 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 6
- Lines of code: 13

## Source Code

```cython
cimport quantlib.termstructures._inflation_term_structure as _its
from libcpp cimport bool as cbool
from quantlib.handle cimport shared_ptr, RelinkableHandle

cdef class InflationTermStructure:
    cdef shared_ptr[_its.InflationTermStructure] _thisptr

cdef class ZeroInflationTermStructure(InflationTermStructure):
   cdef RelinkableHandle[_its.ZeroInflationTermStructure] _handle

cdef class YoYInflationTermStructure(InflationTermStructure):
   cdef RelinkableHandle[_its.YoYInflationTermStructure] _handle

```

## Detailed Analysis

### Classes Defined

- `InflationTermStructure`
- `ZeroInflationTermStructure`
- `YoYInflationTermStructure`

## Keywords Extracted

6 keywords identified (see `inflation_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.termstructures._inflation_term_structure`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
