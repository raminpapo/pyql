# Documentation: vanillaoption.pxd

## File Metadata

- **Path:** `quantlib/instruments/vanillaoption.pxd`
- **Size:** 96 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from .oneassetoption cimport OneAssetOption

cdef class VanillaOption(OneAssetOption):
    pass

```

## Detailed Analysis

### Classes Defined

- `VanillaOption`

## Keywords Extracted

2 keywords identified (see `vanillaoption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.oneassetoption`
- `OneAssetOption`

---
*Generated: 2025-11-18 08:04:21*
