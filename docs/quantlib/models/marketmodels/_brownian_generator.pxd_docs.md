# Documentation: _brownian_generator.pxd

## File Metadata

- **Path:** `quantlib/models/marketmodels/_brownian_generator.pxd`
- **Size:** 507 bytes (15 lines)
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
from libcpp.vector cimport vector
from quantlib.types cimport Real, Size
from quantlib.handle cimport shared_ptr

cdef extern from 'ql/models/marketmodels/browniangenerator.hpp' namespace 'QuantLib' nogil:
    cdef cppclass BrownianGenerator:
        Real nextStep(vector[Real]&) except +
        Real nextPath()

        Size numberOfFactors() const
        Size numberOfSteps() const

    cdef cppclass BrownianGeneratorFactory:
        shared_ptr[BrownianGenerator] create(Size factor, Size steps) const

```

## Detailed Analysis

### Classes Defined

- `BrownianGenerator`
- `BrownianGeneratorFactory`

## Keywords Extracted

4 keywords identified (see `_brownian_generator.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.types`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
