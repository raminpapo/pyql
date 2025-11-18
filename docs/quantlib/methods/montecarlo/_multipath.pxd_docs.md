# Documentation: _multipath.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/_multipath.pxd`
- **Size:** 589 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 16

## Source Code

```cython
from quantlib.types cimport Real, Size
from quantlib.math._array cimport Array
from quantlib._time_grid cimport TimeGrid
from libcpp.vector cimport vector
from ._path cimport Path

cdef extern from 'ql/methods/montecarlo/multipath.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MultiPath:
        MultiPath(MultiPath&) # default copy constructor
        MultiPath(Size nAsset, const TimeGrid& timeGrid)
        MultiPath(vector[Path] multiPath)
        Size assetNumber()
        Size pathSize()
        const Path& at(Size j) except +IndexError
        const Path& operator[](Size j)

```

## Detailed Analysis

### Classes Defined

- `MultiPath`

## Keywords Extracted

3 keywords identified (see `_multipath.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._path`
- `Array`
- `Path`
- `Real`
- `TimeGrid`
- `libcpp.vector`
- `quantlib._time_grid`
- `quantlib.math._array`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
