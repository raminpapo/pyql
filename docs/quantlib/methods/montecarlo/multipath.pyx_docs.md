# Documentation: multipath.pyx

## File Metadata

- **Path:** `quantlib/methods/montecarlo/multipath.pyx`
- **Size:** 452 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 16

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.types cimport Size
from quantlib.time_grid cimport TimeGrid
from libcpp.utility cimport move
from .path cimport Path
from . cimport _path

cdef class MultiPath:
    def __init__(self, Size n_assets, TimeGrid time_grid):
        pass

    def __getitem__(self, Size j):
        cdef Path p = Path.__new__(Path)
        p._thisptr = new _path.Path(deref(self._thisptr)[j])
        return p

```

## Detailed Analysis

### Classes Defined

- `MultiPath`

### Functions/Methods

- `__init__()`
- `__getitem__()`

## Keywords Extracted

5 keywords identified (see `multipath.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.path`
- `Path`
- `Size`
- `TimeGrid`
- `_path`
- `cython.operator`
- `dereference`
- `libcpp.utility`
- `move`
- `quantlib.time_grid`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
