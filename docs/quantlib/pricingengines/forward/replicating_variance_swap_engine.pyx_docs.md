# Documentation: replicating_variance_swap_engine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/forward/replicating_variance_swap_engine.pyx`
- **Size:** 1,821 bytes (44 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """Variance-swap pricing engine using replicating cost

       as described in [1]_.

       Parameters
       ----------
       process : :class:`~quantlib.processes.black_scholes_process.GeneralizedBlackScholesProcess`
       call_strikes : list of :obj:`Real`
       put_strikes : list of :obj:`Real`
       dk : Real, default 5.0

       References
       ----------
       .. [1] Demeterfi, Derman, Kamal & Zou, "A Guide to Volatility and Variance Swaps", 1999

    """

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 44

## Source Code

```cython
include '../../types.pxi'

from libcpp.vector cimport vector
from quantlib.handle cimport shared_ptr, static_pointer_cast
from quantlib.processes.black_scholes_process cimport GeneralizedBlackScholesProcess
from quantlib.processes._black_scholes_process cimport GeneralizedBlackScholesProcess as _GeneralizedBlackScholesProcess
from quantlib.pricingengines._pricing_engine cimport PricingEngine as _PricingEngine
from quantlib.pricingengines.engine cimport PricingEngine
from ._replicating_variance_swap_engine cimport ReplicatingVarianceSwapEngine as _ReplicatingVarianceSwapEngine

cdef class ReplicatingVarianceSwapEngine(PricingEngine):
    """Variance-swap pricing engine using replicating cost

       as described in [1]_.

       Parameters
       ----------
       process : :class:`~quantlib.processes.black_scholes_process.GeneralizedBlackScholesProcess`
       call_strikes : list of :obj:`Real`
       put_strikes : list of :obj:`Real`
       dk : Real, default 5.0

       References
       ----------
       .. [1] Demeterfi, Derman, Kamal & Zou, "A Guide to Volatility and Variance Swaps", 1999

    """

    def __init__(self,
                 GeneralizedBlackScholesProcess process,
                 vector[Real] call_strikes,
                 vector[Real] put_strikes,
                 Real dk = 5.0,
                 ):
        # build the ptr
        cdef shared_ptr[_GeneralizedBlackScholesProcess] process_ptr = \
             static_pointer_cast[_GeneralizedBlackScholesProcess](process._thisptr)

        self._thisptr.reset(new \
                        _ReplicatingVarianceSwapEngine(process_ptr,
                                                       dk,
                                                       call_strikes,
                                                       put_strikes))

```

## Detailed Analysis

### Classes Defined

- `ReplicatingVarianceSwapEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `replicating_variance_swap_engine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `._replicating_variance_swap_engine`
- `GeneralizedBlackScholesProcess`
- `PricingEngine`
- `ReplicatingVarianceSwapEngine`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.pricingengines.engine`
- `quantlib.processes._black_scholes_process`
- `quantlib.processes.black_scholes_process`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
