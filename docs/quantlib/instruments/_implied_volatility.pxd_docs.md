# Documentation: _implied_volatility.pxd

## File Metadata

- **Path:** `quantlib/instruments/_implied_volatility.pxd`
- **Size:** 1,820 bytes (45 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 45

## Source Code

```cython
"""
 Copyright (C) 2015, Enthought Inc
 Copyright (C) 2015, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.types cimport Natural, Real, Volatility
from quantlib.handle cimport Handle, shared_ptr
cimport quantlib.termstructures._yield_term_structure as _yts
cimport quantlib.time._daycounter as _dc
from quantlib.quotes._simplequote cimport SimpleQuote
cimport quantlib._instrument as _ins
cimport quantlib.pricingengines._pricing_engine as _pe


cimport quantlib.processes._black_scholes_process as _bs

cdef extern from 'ql/instruments/impliedvolatility.hpp' namespace 'QuantLib::detail':

    cdef cppclass ImpliedVolatilityHelper:
        pass

    # The returned process is equal to the passed one, except
    # for the volatility which is flat and whose value is driven
    # by the passed quote.

    cdef shared_ptr[_bs.GeneralizedBlackScholesProcess] IVH_clone \
         'QuantLib::detail::ImpliedVolatilityHelper::clone'(
                     shared_ptr[_bs.GeneralizedBlackScholesProcess]& process,
                     shared_ptr[SimpleQuote]& quote) except +

    # QuantLib::ImpliedVolatilityHelper static methods
    cdef Volatility IVH_calculate \
         'QuantLib::detail::ImpliedVolatilityHelper::calculate'(_ins.Instrument& instrument,
                             _pe.PricingEngine& engine,
                             SimpleQuote& volQuote,
                             Real targetValue,
                             Real accuracy,
                             Natural maxEvaluations,
                             Volatility minVol,
                             Volatility maxVol) except +

```

## Detailed Analysis

### Classes Defined

- `ImpliedVolatilityHelper`

## Keywords Extracted

13 keywords identified (see `_implied_volatility.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `Natural`
- `SimpleQuote`
- `quantlib._instrument`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._black_scholes_process`
- `quantlib.quotes._simplequote`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._daycounter`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
