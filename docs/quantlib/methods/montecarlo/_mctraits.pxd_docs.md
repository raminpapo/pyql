# Documentation: _mctraits.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/_mctraits.pxd`
- **Size:** 173 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 6

## Source Code

```cython
cdef extern from 'ql/methods/montecarlo/mctraits.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MultiVariate:
        pass
    cdef cppclass SingleVariate:
        pass

```

## Detailed Analysis

### Classes Defined

- `MultiVariate`
- `SingleVariate`

## Keywords Extracted

4 keywords identified (see `_mctraits.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
