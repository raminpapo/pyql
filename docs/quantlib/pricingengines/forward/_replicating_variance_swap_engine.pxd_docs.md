# Documentation: _replicating_variance_swap_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/forward/_replicating_variance_swap_engine.pxd`
- **Size:** 699 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 19

## Source Code

```cython
include '../../types.pxi'

from libcpp.vector cimport vector
from quantlib.handle cimport shared_ptr

from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.processes._black_scholes_process cimport GeneralizedBlackScholesProcess

cdef extern from 'ql/pricingengines/forward/replicatingvarianceswapengine.hpp' namespace 'QuantLib':

    cdef cppclass ReplicatingVarianceSwapEngine(PricingEngine):

        ReplicatingVarianceSwapEngine(
             shared_ptr[GeneralizedBlackScholesProcess]& process,
             Real dk, # = 5.0,
             vector[Real]& callStrikes, #= vector[Real](),
             vector[Real]& putStrikes, #= vector[Real]()
             ) except +

```

## Detailed Analysis

### Classes Defined

- `ReplicatingVarianceSwapEngine`

## Keywords Extracted

3 keywords identified (see `_replicating_variance_swap_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `GeneralizedBlackScholesProcess`
- `PricingEngine`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._black_scholes_process`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
