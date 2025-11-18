# Documentation: _sample.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/_sample.pxd`
- **Size:** 222 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 7

## Source Code

```cython
from quantlib.types cimport Real
cdef extern from 'ql/methods/montecarlo/sample.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Sample[T]:
        T value
        Real weight
        Sample(const T& value, Real weight)

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_sample.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
