# Documentation: smilesection.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/smilesection.pxd`
- **Size:** 149 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from . cimport _smilesection as _ss

cdef class SmileSection:
    cdef shared_ptr[_ss.SmileSection] _thisptr

```

## Detailed Analysis

### Classes Defined

- `SmileSection`

## Keywords Extracted

3 keywords identified (see `smilesection.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_smilesection`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
