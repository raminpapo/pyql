# Documentation: mchestonhullwhiteengine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/mchestonhullwhiteengine.pyx`
- **Size:** 1,357 bytes (32 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 32

## Source Code

```cython
from quantlib.types cimport BigNatural, Integer, Real, Size
from libcpp cimport bool
from quantlib.handle cimport static_pointer_cast
from quantlib.utilities.null cimport Null
from quantlib.processes.hybrid_heston_hullwhite_process cimport HybridHestonHullWhiteProcess
cimport quantlib.processes._hybrid_heston_hullwhite_process as _hhwp
from quantlib._defines cimport QL_MAX_INTEGER
from . cimport _mchestonhullwhiteengine as _mchhw

cdef class MCHestonHullWhiteEngine(MCVanillaEngine):
    def __init__(self, HybridHestonHullWhiteProcess sp,
                 Size time_steps=Null[Size](),
                 Size time_steps_per_year=Null[Size](),
                 bool antithetic_variate=True,
                 bool control_variate=True,
                 Size required_samples=Null[Size](),
                 Real required_tolerance=Null[Real](),
                 Size max_samples=QL_MAX_INTEGER,
                 BigNatural seed=0):
        self._thisptr.reset(
            new _mchhw.MCHestonHullWhiteEngine(
                static_pointer_cast[_hhwp.HybridHestonHullWhiteProcess](sp._thisptr),
                time_steps,
                time_steps_per_year,
                antithetic_variate,
                control_variate,
                required_samples,
                required_tolerance,
                max_samples,
            seed)
        )

```

## Detailed Analysis

### Classes Defined

- `MCHestonHullWhiteEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `mchestonhullwhiteengine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `BigNatural`
- `HybridHestonHullWhiteProcess`
- `Null`
- `QL_MAX_INTEGER`
- `_mchestonhullwhiteengine`
- `bool`
- `libcpp`
- `quantlib._defines`
- `quantlib.handle`
- `quantlib.processes._hybrid_heston_hullwhite_process`
- `quantlib.processes.hybrid_heston_hullwhite_process`
- `quantlib.types`
- `quantlib.utilities.null`
- `static_pointer_cast`

---
*Generated: 2025-11-18 08:04:21*
