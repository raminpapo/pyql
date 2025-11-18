# Documentation: mceuropeanhestonengine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/mceuropeanhestonengine.pyx`
- **Size:** 1,140 bytes (27 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 27

## Source Code

```cython
from quantlib.types cimport BigNatural, Integer, Real, Size
from libcpp cimport bool
from quantlib._defines cimport QL_MAX_INTEGER
from quantlib.handle cimport static_pointer_cast
from quantlib.utilities.null cimport Null
from quantlib.processes.heston_process cimport HestonProcess
cimport quantlib.processes._heston_process as _hp
from . cimport _mceuropeanhestonengine as _mceh

cdef class MCEuropeanHestonEngine(MCVanillaEngine):

    def __init__(self, HestonProcess process, Size time_steps=Null[Size](),
                 Size steps_per_year=Null[Size](), bool antithetic_variate=True,
                 Size required_samples=Null[Integer](), Real required_tolerance=Null[Real](),
                 Size max_samples=QL_MAX_INTEGER,
                 BigNatural seed=0):
        self._thisptr.reset(
            new _mceh.MCEuropeanHestonEngine(
                static_pointer_cast[_hp.HestonProcess](process._thisptr),
                time_steps,
                steps_per_year,
                antithetic_variate,
                required_samples,
                required_tolerance,
                max_samples,
                seed))

```

## Detailed Analysis

### Classes Defined

- `MCEuropeanHestonEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `mceuropeanhestonengine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `BigNatural`
- `HestonProcess`
- `Null`
- `QL_MAX_INTEGER`
- `_mceuropeanhestonengine`
- `bool`
- `libcpp`
- `quantlib._defines`
- `quantlib.handle`
- `quantlib.processes._heston_process`
- `quantlib.processes.heston_process`
- `quantlib.types`
- `quantlib.utilities.null`
- `static_pointer_cast`

---
*Generated: 2025-11-18 08:04:21*
