# Documentation: _black_scholes_process.pxd

## File Metadata

- **Path:** `quantlib/processes/_black_scholes_process.pxd`
- **Size:** 1,657 bytes (48 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 3
- Functions/Methods: 4
- Lines of code: 48

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../types.pxi'

from quantlib.handle cimport Handle, shared_ptr
from quantlib.termstructures.yields._flat_forward cimport YieldTermStructure
cimport quantlib._quote as _qt
from quantlib._stochastic_process cimport StochasticProcess1D
from quantlib.termstructures.volatility.equityfx._black_vol_term_structure cimport BlackVolTermStructure

cdef extern from 'ql/processes/blackscholesprocess.hpp' namespace 'QuantLib':

    cdef cppclass GeneralizedBlackScholesProcess(StochasticProcess1D):
        GeneralizedBlackScholesProcess()
        GeneralizedBlackScholesProcess(
            Handle[_qt.Quote]& x0,
            Handle[YieldTermStructure]& dividendTS,
            Handle[YieldTermStructure]& riskFreeTS,
            Handle[BlackVolTermStructure]& blackVolTS,
        )

    cdef cppclass BlackScholesProcess(GeneralizedBlackScholesProcess):
        BlackScholesProcess(
            Handle[_qt.Quote]& x0,
            Handle[YieldTermStructure]& riskFreeTS,
            Handle[BlackVolTermStructure]& blackVolTS,
        )


    cdef cppclass BlackScholesMertonProcess(GeneralizedBlackScholesProcess):
        BlackScholesMertonProcess(
            Handle[_qt.Quote]& x0,
            Handle[YieldTermStructure]& dividendTS,
            Handle[YieldTermStructure]& riskFreeTS,
            Handle[BlackVolTermStructure]& blackVolTS,
        )





```

## Detailed Analysis

### Classes Defined

- `GeneralizedBlackScholesProcess`
- `BlackScholesProcess`
- `BlackScholesMertonProcess`

## Keywords Extracted

13 keywords identified (see `_black_scholes_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `BlackVolTermStructure`
- `Handle`
- `StochasticProcess1D`
- `YieldTermStructure`
- `quantlib._quote`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.termstructures.volatility.equityfx._black_vol_term_structure`
- `quantlib.termstructures.yields._flat_forward`

---
*Generated: 2025-11-18 08:04:21*
