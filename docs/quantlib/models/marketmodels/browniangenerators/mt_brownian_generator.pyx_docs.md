# Documentation: mt_brownian_generator.pyx

## File Metadata

- **Path:** `quantlib/models/marketmodels/browniangenerators/mt_brownian_generator.pyx`
- **Size:** 459 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 12

## Source Code

```cython
from quantlib.types cimport Size
from . cimport _mt_brownian_generator as _mtbg

cdef class MTBrownianGenerator(BrownianGenerator):
    def __init__(self, Size factors, Size steps, unsigned long seed=0):
        self.gen.reset(new _mtbg.MTBrownianGenerator(factors, steps, seed))


cdef class MTBrownianGeneratorFactory(BrownianGeneratorFactory):
    def __init__(self, unsigned long seed=0):
        self.factory = new _mtbg.MTBrownianGeneratorFactory(seed)

```

## Detailed Analysis

### Classes Defined

- `MTBrownianGenerator`
- `MTBrownianGeneratorFactory`

### Functions/Methods

- `__init__()`
- `__init__()`

## Keywords Extracted

4 keywords identified (see `mt_brownian_generator.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Size`
- `_mt_brownian_generator`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
