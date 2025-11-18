# Documentation: sabr_interpolated_smilesection.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/sabr_interpolated_smilesection.pxd`
- **Size:** 160 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 6

## Source Code

```cython
from . cimport _sabr_interpolated_smilesection as _sis
from .smilesection cimport SmileSection

cdef class SabrInterpolatedSmileSection(SmileSection):
    pass

```

## Detailed Analysis

### Classes Defined

- `SabrInterpolatedSmileSection`

## Keywords Extracted

2 keywords identified (see `sabr_interpolated_smilesection.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.smilesection`
- `SmileSection`
- `_sabr_interpolated_smilesection`

---
*Generated: 2025-11-18 08:04:21*
