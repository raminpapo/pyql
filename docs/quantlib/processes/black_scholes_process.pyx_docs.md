# Documentation: black_scholes_process.pyx

## File Metadata

- **Path:** `quantlib/processes/black_scholes_process.pyx`
- **Size:** 2,055 bytes (54 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 7
- Lines of code: 54

## Source Code

```cython
include '../types.pxi'

from . cimport _black_scholes_process as _bsp
cimport quantlib._stochastic_process as _sp

from quantlib.handle cimport Handle, shared_ptr, dynamic_pointer_cast
from quantlib.quote cimport Quote
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
cimport quantlib.termstructures.volatility.equityfx._black_vol_term_structure as _bvts
from quantlib.termstructures.volatility.equityfx.black_vol_term_structure cimport BlackVolTermStructure


cdef class GeneralizedBlackScholesProcess(StochasticProcess1D):
    pass

cdef class BlackScholesProcess(GeneralizedBlackScholesProcess):

    def __init__(self, Quote x0 not None, HandleYieldTermStructure risk_free_ts not None,
                 BlackVolTermStructure black_vol_ts not None):

        cdef Handle[_bvts.BlackVolTermStructure] black_vol_ts_handle = \
            Handle[_bvts.BlackVolTermStructure](
                dynamic_pointer_cast[_bvts.BlackVolTermStructure](black_vol_ts._thisptr)
            )

        self._thisptr = shared_ptr[_sp.StochasticProcess]( new \
            _bsp.BlackScholesProcess(
                x0.handle(),
                risk_free_ts.handle,
                black_vol_ts_handle
            )
        )

cdef class BlackScholesMertonProcess(GeneralizedBlackScholesProcess):

    def __init__(self,
                 Quote x0 not None,
                 HandleYieldTermStructure dividend_ts not None,
                 HandleYieldTermStructure risk_free_ts not None,
                 BlackVolTermStructure black_vol_ts not None):

        cdef Handle[_bvts.BlackVolTermStructure] black_vol_ts_handle = \
            Handle[_bvts.BlackVolTermStructure](
                dynamic_pointer_cast[_bvts.BlackVolTermStructure](black_vol_ts._thisptr)
            )

        self._thisptr = shared_ptr[_sp.StochasticProcess]( new \
            _bsp.BlackScholesMertonProcess(
                x0.handle(),
                dividend_ts.handle,
                risk_free_ts.handle,
                black_vol_ts_handle
            ))

```

## Detailed Analysis

### Classes Defined

- `GeneralizedBlackScholesProcess`
- `BlackScholesProcess`
- `BlackScholesMertonProcess`

### Functions/Methods

- `__init__()`
- `__init__()`

## Keywords Extracted

6 keywords identified (see `black_scholes_process.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `BlackVolTermStructure`
- `Handle`
- `HandleYieldTermStructure`
- `Quote`
- `_black_scholes_process`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.quote`
- `quantlib.termstructures.volatility.equityfx._black_vol_term_structure`
- `quantlib.termstructures.volatility.equityfx.black_vol_term_structure`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
