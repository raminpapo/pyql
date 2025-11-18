# Documentation: _multipathgenerator.pxd

## File Metadata

- **Path:** `quantlib/methods/montecarlo/_multipathgenerator.pxd`
- **Size:** 733 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 19

## Source Code

```cython
from libcpp cimport bool
from quantlib.handle cimport shared_ptr

from quantlib._time_grid cimport TimeGrid
from libcpp.vector cimport vector
from ._multipath cimport MultiPath
from ._sample cimport Sample
from quantlib._stochastic_process cimport StochasticProcess

cdef extern from 'ql/methods/montecarlo/multipathgenerator.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MultiPathGenerator[GSG]:
        ctypedef Sample[MultiPath] sample_type
        MultiPathGenerator(const shared_ptr[StochasticProcess]&,
                           const TimeGrid&,
                           GSG generator,
                           bool brownianBridge) # = false)
        const sample_type& next()
        const sample_type& antithetic()

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

5 keywords identified (see `_multipathgenerator.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._multipath`
- `._sample`
- `MultiPath`
- `Sample`
- `StochasticProcess`
- `TimeGrid`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib._stochastic_process`
- `quantlib._time_grid`
- `quantlib.handle`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
