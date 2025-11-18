# Documentation: yield_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yield_term_structure.pxd`
- **Size:** 376 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 10

## Source Code

```cython
from ..termstructure cimport TermStructure
cimport quantlib.termstructures._yield_term_structure as _yts
from quantlib.handle cimport RelinkableHandle, shared_ptr

cdef class YieldTermStructure(TermStructure):
    cdef inline _yts.YieldTermStructure* as_yts_ptr(self) except NULL

cdef class HandleYieldTermStructure:
    cdef RelinkableHandle[_yts.YieldTermStructure] handle

```

## Detailed Analysis

### Classes Defined

- `YieldTermStructure`
- `HandleYieldTermStructure`

## Keywords Extracted

5 keywords identified (see `yield_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..termstructure`
- `RelinkableHandle`
- `TermStructure`
- `quantlib.handle`
- `quantlib.termstructures._yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
