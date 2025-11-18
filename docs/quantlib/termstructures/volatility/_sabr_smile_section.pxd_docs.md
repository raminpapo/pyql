# Documentation: _sabr_smile_section.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/_sabr_smile_section.pxd`
- **Size:** 196 bytes (6 lines)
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
from ._smilesection cimport SmileSection

cdef extern from 'ql/termstructures/volatility/sabrsmilesection.hpp' namespace 'QuantLib':
    cdef cppclass SabrSmileSection(SmileSection):
        pass

```

## Detailed Analysis

### Classes Defined

- `SabrSmileSection`

## Keywords Extracted

3 keywords identified (see `_sabr_smile_section.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._smilesection`
- `SmileSection`

---
*Generated: 2025-11-18 08:04:21*
