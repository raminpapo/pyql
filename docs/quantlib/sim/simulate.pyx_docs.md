# Documentation: simulate.pyx

## File Metadata

- **Path:** `quantlib/sim/simulate.pyx`
- **Size:** 1,404 bytes (43 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """Draws random paths from a stochastic process.

    Parameters
    ----------
    process : StochasticProcess
        Process to simulate.
    nbPath : int
        Number of paths.
    grid : TimeGrid
        Time grid for the simulation.
    seed : int
        Seed for the random number generator.
    antithetic : bool (default True)
        Use antithetic variables.
    """

**Code Statistics:**
- Classes: 0
- Functions/Methods: 3
- Lines of code: 43

## Source Code

```cython
include '../types.pxi'

from cython.operator cimport dereference as deref
from quantlib.handle cimport shared_ptr
from libcpp cimport bool

cimport quantlib._stochastic_process as _sp

from quantlib.stochastic_process cimport StochasticProcess
from quantlib.time_grid cimport TimeGrid
cimport quantlib._time_grid as _tg

import numpy as np
cimport numpy as cnp

cdef extern from "simulate_support_code.hpp" namespace 'PyQL':

    void simulateMP(const shared_ptr[_sp.StochasticProcess]& process,
                    int nbPaths, _tg.TimeGrid& grid, BigNatural seed,
                    bool antithetic_variates, double *res) except +

def simulate_process(StochasticProcess process not None, int nbPaths, TimeGrid grid,
                     BigNatural seed, bool antithetic=True):
    """Draws random paths from a stochastic process.

    Parameters
    ----------
    process : StochasticProcess
        Process to simulate.
    nbPath : int
        Number of paths.
    grid : TimeGrid
        Time grid for the simulation.
    seed : int
        Seed for the random number generator.
    antithetic : bool (default True)
        Use antithetic variables.
    """
    cdef cnp.ndarray[cnp.double_t, ndim=2] res = np.empty(
        (grid._thisptr.size(), nbPaths), dtype=np.double, order='F')
    simulateMP(process._thisptr, nbPaths, grid._thisptr, seed, antithetic, <double*> res.data)
    return res

```

## Detailed Analysis


### Functions/Methods

- `simulate_process()`

## Keywords Extracted

3 keywords identified (see `simulate.pyx_kw.md`)

## Related Files

**Imported modules:**

- `StochasticProcess`
- `TimeGrid`
- `a`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `numpy`
- `quantlib._stochastic_process`
- `quantlib._time_grid`
- `quantlib.handle`
- `quantlib.stochastic_process`
- `quantlib.time_grid`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
