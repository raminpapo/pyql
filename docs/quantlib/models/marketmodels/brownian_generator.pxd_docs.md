# Documentation: brownian_generator.pxd

## File Metadata

- **Path:** `quantlib/models/marketmodels/brownian_generator.pxd`
- **Size:** 245 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 9

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from . cimport _brownian_generator as _bg

cdef class BrownianGenerator:
    cdef shared_ptr[_bg.BrownianGenerator] gen

cdef class BrownianGeneratorFactory:
    cdef _bg.BrownianGeneratorFactory* factory

```

## Detailed Analysis

### Classes Defined

- `BrownianGenerator`
- `BrownianGeneratorFactory`

## Keywords Extracted

5 keywords identified (see `brownian_generator.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_brownian_generator`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
