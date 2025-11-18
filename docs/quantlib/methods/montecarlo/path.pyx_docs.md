# Documentation: path.pyx

## File Metadata

- **Path:** `quantlib/methods/montecarlo/path.pyx`
- **Size:** 811 bytes (29 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 8
- Lines of code: 29

## Source Code

```cython
from cpython.ref cimport Py_INCREF
from quantlib.time_grid cimport TimeGrid
from quantlib.math.array cimport Array
from quantlib.types cimport Size
cimport numpy as np

np.import_array()

cdef class Path:
    def __init__(self, TimeGrid time_grid, Array values=Array()):
        self._thisptr = new _path.Path(time_grid._thisptr, values._thisptr)

    def __dealloc__(self):
        del self._thisptr

    def __len__(self):
        return self.this.length()

    def __getitem__(self, Size i):
        return self.this[i]

    def to_ndarray(self):
        cdef np.npy_intp[1] dims
        dims[0] = self.this.length()
        cdef arr = np.PyArray_SimpleNewFromData(1, &dims[0], np.NPY_DOUBLE, <void*>(&self._thisptr[0]))
        Py_INCREF(self)
        np.PyArray_SetBaseObject(arr, self)
        return arr

```

## Detailed Analysis

### Classes Defined

- `Path`

### Functions/Methods

- `__init__()`
- `__dealloc__()`
- `__len__()`
- `__getitem__()`
- `to_ndarray()`

## Keywords Extracted

10 keywords identified (see `path.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Array`
- `Py_INCREF`
- `Size`
- `TimeGrid`
- `cpython.ref`
- `numpy`
- `quantlib.math.array`
- `quantlib.time_grid`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
