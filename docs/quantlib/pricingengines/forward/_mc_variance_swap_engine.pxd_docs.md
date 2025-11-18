# Documentation: _mc_variance_swap_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/forward/_mc_variance_swap_engine.pxd`
- **Size:** 781 bytes (23 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 23

## Source Code

```cython
include '../../types.pxi'

from libcpp cimport bool

from quantlib.handle cimport shared_ptr
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.processes._black_scholes_process cimport GeneralizedBlackScholesProcess


cdef extern from 'ql/pricingengines/forward/mcvarianceswapengine.hpp' namespace 'QuantLib':

    cdef cppclass MCVarianceSwapEngine[RNG=*, S=*](PricingEngine):
        MCVarianceSwapEngine(
             shared_ptr[GeneralizedBlackScholesProcess]& process,
             Size timeSteps,
             Size timeStepsPerYear,
             bool brownianBridge,
             bool antitheticVariate,
             Size requiredSamples,
             Real requiredTolerance,
             Size maxSamples,
             BigNatural seed) except +

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

4 keywords identified (see `_mc_variance_swap_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `GeneralizedBlackScholesProcess`
- `PricingEngine`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._black_scholes_process`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
