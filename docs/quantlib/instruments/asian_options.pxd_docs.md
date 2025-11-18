# Documentation: asian_options.pxd

## File Metadata

- **Path:** `quantlib/instruments/asian_options.pxd`
- **Size:** 292 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 10

## Source Code

```cython
from .oneassetoption cimport OneAssetOption

cdef extern from 'ql/instruments/averagetype.hpp' namespace 'QuantLib::Average':
    cpdef enum class AverageType "QuantLib::Average::Type":
        Arithmetic
        Geometric

cdef class ContinuousAveragingAsianOption(OneAssetOption):
    pass

```

## Detailed Analysis

### Classes Defined

- `ContinuousAveragingAsianOption`

## Keywords Extracted

5 keywords identified (see `asian_options.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.oneassetoption`
- `OneAssetOption`

---
*Generated: 2025-11-18 08:04:21*
