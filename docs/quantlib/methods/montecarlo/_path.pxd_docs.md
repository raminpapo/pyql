# Documentation: _path.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/_path.pxd`
- **Size:** 496 bytes (15 lines)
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
from libcpp cimport bool
from quantlib.types cimport Real, Size
from quantlib.math._array cimport Array
from quantlib._time_grid cimport TimeGrid

cdef extern from 'ql/methods/montecarlo/path.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Path:
        Path(Path&) # default copy constructor
        Path(TimeGrid timeGrid, Array values) #=Array
        bool empty() const
        Size length()
        Real& at(Size i) except +IndexError
        Real& operator[](Size)
        Real& front()

```

## Detailed Analysis

### Classes Defined

- `Path`

## Keywords Extracted

3 keywords identified (see `_path.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Array`
- `Real`
- `TimeGrid`
- `bool`
- `libcpp`
- `quantlib._time_grid`
- `quantlib.math._array`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
