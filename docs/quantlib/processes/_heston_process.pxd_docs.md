# Documentation: _heston_process.pxd

## File Metadata

- **Path:** `quantlib/processes/_heston_process.pxd`
- **Size:** 2,017 bytes (56 lines)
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
- Classes: 2
- Functions/Methods: 4
- Lines of code: 56

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.handle cimport Handle, shared_ptr
from quantlib.termstructures.yields._flat_forward cimport YieldTermStructure
from quantlib.types cimport Real, Size
cimport quantlib._quote as _qt
from quantlib._stochastic_process cimport StochasticProcess

cdef extern from 'ql/processes/hestonprocess.hpp' namespace 'QuantLib' nogil:

    cdef cppclass HestonProcess(StochasticProcess):
        HestonProcess() # fake empty constructor for Cython
        # fixme: implement the discrization version of the constructor
        enum Discretization:
            pass
        HestonProcess(
            Handle[YieldTermStructure]& riskFreeRate,
            Handle[YieldTermStructure]& dividendYield,
            Handle[_qt.Quote]& s0,
            Real v0, Real kappa,
            Real theta, Real sigma, Real rho, HestonProcess.Discretization d) except +

        Size size() except +
        Real v0() except +
        Real rho() except +
        Real kappa() except +
        Real theta() except +
        Real sigma() except +

        Handle[_qt.Quote] s0()
        Handle[YieldTermStructure] dividendYield()
        Handle[YieldTermStructure] riskeFreeRate()


cdef extern from 'ql/processes/batesprocess.hpp' namespace 'QuantLib' nogil:

    cdef cppclass BatesProcess(HestonProcess):
        BatesProcess(
            Handle[YieldTermStructure]& riskFreeRate,
            Handle[YieldTermStructure]& dividendYield,
            Handle[_qt.Quote]& s0,
            Real v0, Real kappa,
            Real theta, Real sigma, Real rho,
            Real lambda_, Real nu, Real delta, HestonProcess.Discretization d) except +

        Real Lambda 'lambda'() except +
        Real nu() except +
        Real delta() except +

```

## Detailed Analysis

### Classes Defined

- `HestonProcess`
- `BatesProcess`

## Keywords Extracted

12 keywords identified (see `_heston_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `Real`
- `StochasticProcess`
- `YieldTermStructure`
- `quantlib._quote`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.termstructures.yields._flat_forward`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
