# Documentation: optimization.pyx

## File Metadata

- **Path:** `quantlib/math/optimization.pyx`
- **Size:** 1,135 bytes (42 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 8
- Lines of code: 42

## Source Code

```cython
from quantlib.handle cimport shared_ptr, make_shared

from . cimport _optimization as _opt
from quantlib.math.array cimport Array

cdef class OptimizationMethod:
    pass

cdef class LevenbergMarquardt(OptimizationMethod):

    def __init__(self, double epsfcn=1e-8, double xtol=1e-8, double gtol=1e-8):
        self._thisptr = shared_ptr[_opt.OptimizationMethod](
            new _opt.LevenbergMarquardt(
                epsfcn,
                xtol,
                gtol
            )
        )

cdef class EndCriteria:

    def __init__(self, int max_iterations, int max_stationary_state_iterations,
            double root_epsilon, double function_epsilon,
            double gradient_epsilon
    ):
        self._thisptr = make_shared[_opt.EndCriteria](
                max_iterations,
                max_stationary_state_iterations,
                root_epsilon,
                function_epsilon,
                gradient_epsilon
        )


cdef class Constraint:

    def __cinit__(self):
        self._thisptr = make_shared[_opt.Constraint]()

    def test(self, Array a):
        return self._thisptr.get().test(a._thisptr)

```

## Detailed Analysis

### Classes Defined

- `OptimizationMethod`
- `LevenbergMarquardt`
- `EndCriteria`
- `Constraint`

### Functions/Methods

- `__init__()`
- `__init__()`
- `__cinit__()`
- `test()`

## Keywords Extracted

8 keywords identified (see `optimization.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Array`
- `_optimization`
- `quantlib.handle`
- `quantlib.math.array`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
