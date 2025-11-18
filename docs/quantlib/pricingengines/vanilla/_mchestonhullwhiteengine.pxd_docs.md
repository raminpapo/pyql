# Documentation: _mchestonhullwhiteengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/_mchestonhullwhiteengine.pxd`
- **Size:** 1,853 bytes (32 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 32

## Source Code

```cython
from quantlib.types cimport BigNatural, Real, Size
from libcpp cimport bool
from quantlib.processes._hybrid_heston_hullwhite_process cimport HybridHestonHullWhiteProcess
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.handle cimport shared_ptr
from ._mcvanillaengine cimport MCVanillaEngine
from quantlib.methods.montecarlo._mctraits cimport MultiVariate

cdef extern from 'ql/pricingengines/vanilla/mchestonhullwhiteengine.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MCHestonHullWhiteEngine[RNG=*,S=*](MCVanillaEngine[MultiVariate, RNG, S]):
        MCHestonHullWhiteEngine(shared_ptr[HybridHestonHullWhiteProcess]& sp,
                                Size timeSteps,
                                Size timeStepsPerYear,
                                bool antitheticVariate,
                                bool controlVariate,
                                Size requiredSamples,
                                Real requiredTolerance,
                                Size maxSamples,
                                BigNatural seed) except +
    cdef cppclass MakeMCHestonHullWhiteEngine[RNG=*,S=*]:
        MakeMCHestonHullWhiteEngine(shared_ptr[HybridHestonHullWhiteProcess])
        MakeMCHestonHullWhiteEngine& withSteps(Size steps)
        MakeMCHestonHullWhiteEngine& withStepsPerYear(Size steps)
        MakeMCHestonHullWhiteEngine& withAntitheticVariate(bool b = true)
        MakeMCHestonHullWhiteEngine& withControlVariate(bool b = true)
        MakeMCHestonHullWhiteEngine& withSamples(Size samples)
        MakeMCHestonHullWhiteEngine& withAbsoluteTolerance(Real tolerance)
        MakeMCHestonHullWhiteEngine& withMaxSamples(Size samples)
        MakeMCHestonHullWhiteEngine& withSeed(BigNatural seed)
        # conversion to pricing engine
        shared_ptr[PricingEngine] operator() const

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

5 keywords identified (see `_mchestonhullwhiteengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._mcvanillaengine`
- `BigNatural`
- `HybridHestonHullWhiteProcess`
- `MCVanillaEngine`
- `MultiVariate`
- `PricingEngine`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.methods.montecarlo._mctraits`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._hybrid_heston_hullwhite_process`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
