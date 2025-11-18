# Documentation: mt_brownian_generator.pxd

## File Metadata

- **Path:** `quantlib/models/marketmodels/browniangenerators/mt_brownian_generator.pxd`
- **Size:** 214 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from ..brownian_generator cimport BrownianGenerator, BrownianGeneratorFactory

cdef class MTBrownianGenerator(BrownianGenerator):
    pass

cdef class MTBrownianGeneratorFactory(BrownianGeneratorFactory):
    pass

```

## Detailed Analysis

### Classes Defined

- `MTBrownianGenerator`
- `MTBrownianGeneratorFactory`

## Keywords Extracted

3 keywords identified (see `mt_brownian_generator.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..brownian_generator`
- `BrownianGenerator`

---
*Generated: 2025-11-18 08:04:21*
