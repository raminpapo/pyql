# Documentation: bates_process.pyx

## File Metadata

- **Path:** `quantlib/processes/bates_process.pyx`
- **Size:** 2,084 bytes (62 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 6
- Lines of code: 62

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

from cython.operator cimport dereference as deref
cimport quantlib._stochastic_process as _sp
from ._heston_process cimport BatesProcess as QlBatesProcess
from .heston_process cimport HestonProcess, Discretization, FullTruncation

from quantlib.handle cimport shared_ptr
from quantlib.quote cimport Quote
from quantlib.quotes.simplequote cimport SimpleQuote
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure

cdef class BatesProcess(HestonProcess):

    def __init__(self,
       HandleYieldTermStructure risk_free_rate_ts=HandleYieldTermStructure(),
       HandleYieldTermStructure dividend_ts=HandleYieldTermStructure(),
       Quote s0=SimpleQuote(),
       Real v0=0,
       Real kappa=0,
       Real theta=0,
       Real sigma=0,
       Real rho=0,
       Real lambda_=0,
       Real nu=0,
       Real delta=0,
       Discretization d=FullTruncation):

        self._thisptr = shared_ptr[_sp.StochasticProcess](
            new QlBatesProcess(
                risk_free_rate_ts.handle,
                dividend_ts.handle,
                s0.handle(),
                v0, kappa, theta, sigma, rho,
                lambda_, nu, delta, d))

    def __str__(self):
        return 'Bates process\nv0: %f kappa: %f theta: %f sigma: %f\nrho: %f lambda: %f nu: %f delta: %f' % \
          (self.v0, self.kappa, self.theta, self.sigma,
           self.rho, self.Lambda, self.nu, self.delta)

    property Lambda:
        def __get__(self):
            return (<QlBatesProcess*> self._thisptr.get()).Lambda()

    property nu:
        def __get__(self):
            return (<QlBatesProcess*> self._thisptr.get()).nu()

    property delta:
        def __get__(self):
            return (<QlBatesProcess*> self._thisptr.get()).delta()

```

## Detailed Analysis

### Classes Defined

- `BatesProcess`

### Functions/Methods

- `__init__()`
- `__str__()`
- `__get__()`
- `__get__()`
- `__get__()`

## Keywords Extracted

13 keywords identified (see `bates_process.pyx_kw.md`)

## Related Files

**Imported modules:**

- `._heston_process`
- `.heston_process`
- `BatesProcess`
- `HandleYieldTermStructure`
- `HestonProcess`
- `Quote`
- `SimpleQuote`
- `cython.operator`
- `dereference`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.quote`
- `quantlib.quotes.simplequote`
- `quantlib.termstructures.yield_term_structure`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
