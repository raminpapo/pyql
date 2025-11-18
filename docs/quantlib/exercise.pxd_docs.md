# Documentation: exercise.pxd

## File Metadata

- **Path:** `quantlib/exercise.pxd`
- **Size:** 416 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

        """Exercise types

        Attributes
        ----------
        American
        Bermudan
        European
        """

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 20

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from . cimport _exercise

cdef extern from 'ql/exercise.hpp' namespace 'QuantLib::Exercise' nogil:
    cpdef enum class Type:
        """Exercise types

        Attributes
        ----------
        American
        Bermudan
        European
        """
        American
        Bermudan
        European

cdef class Exercise:
    cdef shared_ptr[_exercise.Exercise] _thisptr

```

## Detailed Analysis

### Classes Defined

- `Type`
- `Exercise`

## Keywords Extracted

6 keywords identified (see `exercise.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `_exercise`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
