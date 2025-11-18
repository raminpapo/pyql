# Documentation: _mcvanillaengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/_mcvanillaengine.pxd`
- **Size:** 1,332 bytes (35 lines)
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
- Functions/Methods: 5
- Lines of code: 35

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""
from quantlib.types cimport BigNatural, Real, Size
from libcpp cimport bool

from quantlib.handle cimport shared_ptr
cimport quantlib._stochastic_process as _sp
from quantlib.pricingengines._pricing_engine cimport PricingEngine


cdef extern from 'ql/math/randomnumbers/rngtraits.hpp' namespace 'QuantLib' nogil:
    cdef cppclass PseudoRandom:
        pass
    cdef cppclass LowDiscrepancy:
        pass

cdef extern from 'ql/pricingengines/vanilla/mcvanillaengine.hpp' namespace 'QuantLib' nogil:
    cdef cppclass MCVanillaEngine[MC, RNG, S=*, INST=*](PricingEngine):
        MCVanillaEngine(shared_ptr[_sp.StochasticProcess]& sp,
                        Size timeSteps,
                        Size timeStepsPerYear,
                        bool brownianBridge,
                        bool anitheticVariate,
                        bool controlVariate,
                        Size requiredSamples,
                        Real requiredTolerance,
                        Size maxSamples,
                        BigNatural seed)

```

## Detailed Analysis

### Classes Defined

- `PseudoRandom`
- `LowDiscrepancy`

## Keywords Extracted

15 keywords identified (see `_mcvanillaengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `BigNatural`
- `PricingEngine`
- `bool`
- `libcpp`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
