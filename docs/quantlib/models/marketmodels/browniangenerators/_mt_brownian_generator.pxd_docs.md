# Documentation: _mt_brownian_generator.pxd

## File Metadata

- **Path:** `quantlib/models/marketmodels/browniangenerators/_mt_brownian_generator.pxd`
- **Size:** 709 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 15

## Source Code

```cython
from quantlib.types cimport Size
from quantlib.types cimport Real, Size
from quantlib.handle cimport shared_ptr
from .._brownian_generator cimport BrownianGenerator, BrownianGeneratorFactory

cdef extern from 'ql/models/marketmodels/browniangenerators/mtbrowniangenerator.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MTBrownianGenerator(BrownianGenerator):
        MTBrownianGenerator(Size factors,
                            Size steps,
                            unsigned long seed) # = 0

    cdef cppclass MTBrownianGeneratorFactory(BrownianGeneratorFactory):
        MTBrownianGeneratorFactory(unsigned long seed) # = 0
        shared_ptr[BrownianGenerator] create(Size factor, Size steps) const

```

## Detailed Analysis

### Classes Defined

- `MTBrownianGenerator`
- `MTBrownianGeneratorFactory`

## Keywords Extracted

4 keywords identified (see `_mt_brownian_generator.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._brownian_generator`
- `BrownianGenerator`
- `Real`
- `Size`
- `quantlib.handle`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
