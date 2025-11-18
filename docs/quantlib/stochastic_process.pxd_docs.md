# Documentation: stochastic_process.pxd

## File Metadata

- **Path:** `quantlib/stochastic_process.pxd`
- **Size:** 378 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 13

## Source Code

```cython
from quantlib.handle cimport shared_ptr
cimport quantlib._stochastic_process as _sp

cdef class StochasticProcess:
    cdef shared_ptr[_sp.StochasticProcess] _thisptr

cdef inline _sp.StochasticProcess1D* _get_StochasticProcess1D(
    StochasticProcess proc):
    return <_sp.StochasticProcess1D*>proc._thisptr.get()

cdef class StochasticProcess1D(StochasticProcess):
    pass

```

## Detailed Analysis

### Classes Defined

- `StochasticProcess`
- `StochasticProcess1D`

## Keywords Extracted

5 keywords identified (see `stochastic_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib._stochastic_process`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
