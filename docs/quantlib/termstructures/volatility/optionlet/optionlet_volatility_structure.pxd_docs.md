# Documentation: optionlet_volatility_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/optionlet/optionlet_volatility_structure.pxd`
- **Size:** 199 bytes (6 lines)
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
from . cimport _optionlet_volatility_structure as _ov

cdef class OptionletVolatilityStructure:
    cdef shared_ptr[_ov.OptionletVolatilityStructure] _thisptr

```

## Detailed Analysis

### Classes Defined

- `OptionletVolatilityStructure`

## Keywords Extracted

3 keywords identified (see `optionlet_volatility_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_optionlet_volatility_structure`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
