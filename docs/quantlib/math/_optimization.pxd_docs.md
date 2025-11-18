# Documentation: _optimization.pxd

## File Metadata

- **Path:** `quantlib/math/_optimization.pxd`
- **Size:** 1,177 bytes (47 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 9
- Lines of code: 47

## Source Code

```cython
include '../types.pxi'

from libcpp cimport bool


cimport quantlib.math._array as _arr
cdef extern from 'ql/math/optimization/method.hpp' namespace 'QuantLib':

    cdef cppclass OptimizationMethod:
        pass


cdef extern from 'ql/math/optimization/levenbergmarquardt.hpp' namespace 'QuantLib':

    cdef cppclass LevenbergMarquardt(OptimizationMethod):
        LevenbergMarquardt(
            Real epsfcn,
            Real xtol,
            Real gtol
        )

cdef extern from 'ql/math/optimization/endcriteria.hpp' namespace 'QuantLib':

    cdef cppclass EndCriteria:
        ctypedef enum Type:
            No "None"
            MaxIterations
            StationaryPoint
            StationaryFunctionValue
            StationaryFunctionAccuracy
            ZeroGradientNorm
            Unknown
        EndCriteria(
            Size maxIterations,
            Size maxStationaryStateIterations,
            Real rootEpsilon,
            Real functionEpsilon,
            Real gradientEpsilon
        )


cdef extern from 'ql/math/optimization/constraint.hpp' namespace 'QuantLib':

    cdef cppclass Constraint:
        Constraint()
        bool test(_arr.Array& a)

```

## Detailed Analysis

### Classes Defined

- `OptimizationMethod`
- `LevenbergMarquardt`
- `EndCriteria`
- `Constraint`

## Keywords Extracted

7 keywords identified (see `_optimization.pxd_kw.md`)

## Related Files

**Imported modules:**

- `bool`
- `libcpp`
- `quantlib.math._array`

---
*Generated: 2025-11-18 08:04:21*
