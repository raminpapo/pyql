# Documentation: _time_grid.pxd

## File Metadata

- **Path:** `quantlib/_time_grid.pxd`
- **Size:** 381 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 12

## Source Code

```cython
from quantlib.types cimport Size, Time
from libcpp.vector cimport vector

cdef extern from 'ql/timegrid.hpp' namespace 'QuantLib' nogil:
    cdef cppclass TimeGrid:
        TimeGrid()
        TimeGrid(Time end, Size steps)
        TimeGrid(vector[Time].iterator begin, vector[Time].iterator end)
        Size size()
        Time at(Size i) except +
        Time operator[](Size i)

```

## Detailed Analysis

### Classes Defined

- `TimeGrid`

## Keywords Extracted

3 keywords identified (see `_time_grid.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Size`
- `libcpp.vector`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
