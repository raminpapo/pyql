# Documentation: _hybrid_heston_hullwhite_process.pxd

## File Metadata

- **Path:** `quantlib/processes/_hybrid_heston_hullwhite_process.pxd`
- **Size:** 755 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
from quantlib.types cimport Real
from quantlib.handle cimport shared_ptr
from quantlib._stochastic_process cimport StochasticProcess
from ._heston_process cimport HestonProcess
from ._hullwhite_process cimport HullWhiteForwardProcess

cdef extern from 'ql/processes/hybridhestonhullwhiteprocess.hpp' namespace 'QuantLib' nogil:

    cdef cppclass HybridHestonHullWhiteProcess(StochasticProcess):
        enum Discretization:
            Euler
            BSMHullWhite
        HybridHestonHullWhiteProcess(
            shared_ptr[HestonProcess]& heston_process,
            shared_ptr[HullWhiteForwardProcess]& hullWhiteProcess,
            Real corrEquityShortRate,
            HybridHestonHullWhiteProcess.Discretization discretization) # = BSMHullWhite

```

## Detailed Analysis

### Classes Defined

- `HybridHestonHullWhiteProcess`

## Keywords Extracted

3 keywords identified (see `_hybrid_heston_hullwhite_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._heston_process`
- `._hullwhite_process`
- `HestonProcess`
- `HullWhiteForwardProcess`
- `Real`
- `StochasticProcess`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
