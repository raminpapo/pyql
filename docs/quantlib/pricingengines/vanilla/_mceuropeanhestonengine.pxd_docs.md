# Documentation: _mceuropeanhestonengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/_mceuropeanhestonengine.pxd`
- **Size:** 1,077 bytes (23 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 23

## Source Code

```cython
from quantlib.types cimport BigNatural, Real, Size
from libcpp cimport bool
from quantlib.processes._heston_process cimport HestonProcess
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.handle cimport shared_ptr
from ._mcvanillaengine cimport MCVanillaEngine
from quantlib.methods.montecarlo._mctraits cimport MultiVariate

#needed to prevent a Forward declaration error
cdef extern from 'ql/exercise.hpp':
    pass

cdef extern from 'ql/pricingengines/vanilla/mceuropeanhestonengine.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MCEuropeanHestonEngine[RNG=*,S=*,P=*](MCVanillaEngine[MultiVariate, RNG, S]):
        MCEuropeanHestonEngine(shared_ptr[HestonProcess]& sp,
                               Size timeSteps,
                               Size timeStepsPerYear,
                               bool antitheticVariate,
                               Size requiredSamples,
                               Real requiredTolerance,
                               Size maxSamples,
                               BigNatural seed) except +

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

4 keywords identified (see `_mceuropeanhestonengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._mcvanillaengine`
- `BigNatural`
- `HestonProcess`
- `MCVanillaEngine`
- `MultiVariate`
- `PricingEngine`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.methods.montecarlo._mctraits`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._heston_process`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
