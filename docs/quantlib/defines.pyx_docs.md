# Documentation: defines.pyx

## File Metadata

- **Path:** `quantlib/defines.pyx`
- **Size:** 393 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 13

## Source Code

```cython
from . cimport _defines
from .utilities.null cimport Null
from .types cimport Integer, Real

QL_MIN_INTEGER = _defines.QL_MIN_INTEGER
QL_MAX_INTEGER = _defines.QL_MAX_INTEGER
QL_MIN_REAL = _defines.QL_MIN_REAL
QL_MAX_REAL = _defines.QL_MAX_REAL
QL_MIN_POSITIVE_REAL = _defines.QL_MIN_POSITIVE_REAL
QL_EPSILON = _defines.QL_EPSILON
QL_NULL_REAL = Null[Real]()
QL_NULL_INTEGER = Null[Integer]()

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

8 keywords identified (see `defines.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.types`
- `.utilities.null`
- `Integer`
- `Null`
- `_defines`

---
*Generated: 2025-11-18 08:04:21*
