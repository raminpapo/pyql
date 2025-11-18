# Documentation: hybrid_heston_hullwhite_process.pyx

## File Metadata

- **Path:** `quantlib/processes/hybrid_heston_hullwhite_process.pyx`
- **Size:** 1,145 bytes (24 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 24

## Source Code

```cython
from quantlib.types cimport Real
from quantlib.handle cimport static_pointer_cast
from .hullwhite_process cimport HullWhiteForwardProcess
from .heston_process cimport HestonProcess
from . cimport _hullwhite_process as _hw
from . cimport _heston_process as _hp
from . cimport _hybrid_heston_hullwhite_process as _hhhwp

cdef class HybridHestonHullWhiteProcess(StochasticProcess):
    Euler = Discretization.Euler
    BSMHullWhite = Discretization.BSMHullWhite

    def __init__(self,
                 HestonProcess heston_process,
                 HullWhiteForwardProcess hull_white_process,
                 Real corr_equity_short_rate,
                 Discretization discretization=Discretization.BSMHullWhite):
        self._thisptr.reset(
            new _hhhwp.HybridHestonHullWhiteProcess(static_pointer_cast[_hp.HestonProcess](heston_process._thisptr),
                                                    static_pointer_cast[_hw.HullWhiteForwardProcess](hull_white_process._thisptr),
                                                    corr_equity_short_rate,
                                                    discretization)
        )

```

## Detailed Analysis

### Classes Defined

- `HybridHestonHullWhiteProcess`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `hybrid_heston_hullwhite_process.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.heston_process`
- `.hullwhite_process`
- `HestonProcess`
- `HullWhiteForwardProcess`
- `Real`
- `_heston_process`
- `_hullwhite_process`
- `_hybrid_heston_hullwhite_process`
- `quantlib.handle`
- `quantlib.types`
- `static_pointer_cast`

---
*Generated: 2025-11-18 08:04:21*
