# Documentation: europeanoption.pxd

## File Metadata

- **Path:** `quantlib/instruments/europeanoption.pxd`
- **Size:** 94 bytes (5 lines)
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
from .vanillaoption cimport VanillaOption

cdef class EuropeanOption(VanillaOption):
    pass

```

## Detailed Analysis

### Classes Defined

- `EuropeanOption`

## Keywords Extracted

2 keywords identified (see `europeanoption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.vanillaoption`
- `VanillaOption`

---
*Generated: 2025-11-18 08:04:21*
