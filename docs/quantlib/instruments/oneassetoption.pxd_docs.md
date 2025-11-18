# Documentation: oneassetoption.pxd

## File Metadata

- **Path:** `quantlib/instruments/oneassetoption.pxd`
- **Size:** 167 bytes (6 lines)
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
from ..option cimport Option
from . cimport _oneassetoption as _oa

cdef class OneAssetOption(Option):
    cdef inline _oa.OneAssetOption* as_ptr(self) noexcept nogil

```

## Detailed Analysis

### Classes Defined

- `OneAssetOption`

## Keywords Extracted

3 keywords identified (see `oneassetoption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..option`
- `Option`
- `_oneassetoption`

---
*Generated: 2025-11-18 08:04:21*
