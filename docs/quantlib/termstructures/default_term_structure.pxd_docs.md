# Documentation: default_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/default_term_structure.pxd`
- **Size:** 397 bytes (10 lines)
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
from . cimport _default_term_structure as _dts
from ..termstructure cimport TermStructure
from quantlib.handle cimport RelinkableHandle

cdef class DefaultProbabilityTermStructure(TermStructure):
    cdef _dts.DefaultProbabilityTermStructure* as_dts_ptr(self) noexcept nogil

cdef class HandleDefaultProbabilityTermStructure:
    cdef RelinkableHandle[_dts.DefaultProbabilityTermStructure] handle

```

## Detailed Analysis

### Classes Defined

- `DefaultProbabilityTermStructure`
- `HandleDefaultProbabilityTermStructure`

## Keywords Extracted

5 keywords identified (see `default_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..termstructure`
- `RelinkableHandle`
- `TermStructure`
- `_default_term_structure`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
