# Documentation: _iterativebootstrap.pxd

## File Metadata

- **Path:** `quantlib/termstructures/_iterativebootstrap.pxd`
- **Size:** 669 bytes (15 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 15

## Source Code

```cython
from quantlib.types cimport Real, Size
from libcpp cimport bool

cdef extern from 'ql/termstructures/iterativebootstrap.hpp' namespace 'QuantLib':
    cdef cppclass IterativeBootstrap[C]:
        IterativeBootstrap(Real accuracy)
        IterativeBootstrap(Real accuracy, # = Null<Real>(),
                           Real minValue,  # = Null<Real>(),
                           Real maxValue, # = Null<Real>(),
                           Size maxAttempts, # = 1,
                           Real maxFactor, # = 2.0,
                           Real minFactor, # = 2.0,
                           bool dontThrow, # = false,
                           Size dontThrowSteps)

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_iterativebootstrap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `bool`
- `libcpp`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
