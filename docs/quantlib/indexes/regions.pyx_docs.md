# Documentation: regions.pyx

## File Metadata

- **Path:** `quantlib/indexes/regions.pyx`
- **Size:** 704 bytes (28 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

""" Module that contains all the region implementations.

"""

**Code Statistics:**
- Classes: 5
- Functions/Methods: 10
- Lines of code: 28

## Source Code

```cython
""" Module that contains all the region implementations.

"""

from . cimport _region as _re

from .region cimport Region

cdef class AustraliaRegion(Region):
    def __cinit__(self):
        self._thisptr = <_re.Region*> new _re.AustraliaRegion()

cdef class EURegion(Region):
    def __cinit__(self):
        self._thisptr = <_re.Region*> new _re.EURegion()

cdef class FranceRegion(Region):
    def __cinit__(self):
        self._thisptr = <_re.Region*> new _re.FranceRegion()

cdef class UKRegion(Region):
    def __cinit__(self):
        self._thisptr = <_re.Region*> new _re.UKRegion()

cdef class USRegion(Region):
    def __cinit__(self):
        self._thisptr = <_re.Region*> new _re.USRegion()

```

## Detailed Analysis

### Classes Defined

- `AustraliaRegion`
- `EURegion`
- `FranceRegion`
- `UKRegion`
- `USRegion`

### Functions/Methods

- `__cinit__()`
- `__cinit__()`
- `__cinit__()`
- `__cinit__()`
- `__cinit__()`

## Keywords Extracted

7 keywords identified (see `regions.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.region`
- `Region`
- `_region`

---
*Generated: 2025-11-18 08:04:21*
