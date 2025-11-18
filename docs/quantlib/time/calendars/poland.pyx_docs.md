# Documentation: poland.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/poland.pyx`
- **Size:** 181 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""Poland calendars

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```cython
from . cimport _poland
from ..calendar cimport Calendar

cdef class Poland(Calendar):
    """Poland calendars"""

    def __cinit__(self):

        self._thisptr = _poland.Poland()

```

## Detailed Analysis

### Classes Defined

- `Poland`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `poland.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..calendar`
- `Calendar`
- `_poland`

---
*Generated: 2025-11-18 08:04:21*
