# Documentation: blackkarasinski.pyx

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/blackkarasinski.pyx`
- **Size:** 782 bytes (30 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

Black-Karasinski model

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 30

## Source Code

```cython
"""Black-Karasinski model"""

from quantlib.types cimport Real
cimport quantlib.models._model as _mo
from . cimport _blackkarasinski as _bk
from quantlib.handle cimport shared_ptr
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure

cdef class BlackKarasinski(OneFactorModel):
    r"""Standard Black-Karasinski model

     defined by

     .. math::
        d\ln r_t = (\theta(t) - \alpha \ln r_t)dt + \sigma dW_t,

     where :math:`alpha` and :math:`\sigma` are constants.
    """

    def __init__(self,
       HandleYieldTermStructure term_structure,
       Real a=0.1,
       Real sigma=0.1):

        self._thisptr = shared_ptr[_mo.CalibratedModel](
            new _bk.BlackKarasinski(
                term_structure.handle, a, sigma
	    )
	)

```

## Detailed Analysis

### Classes Defined

- `BlackKarasinski`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `blackkarasinski.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `HandleYieldTermStructure`
- `Real`
- `_blackkarasinski`
- `quantlib.handle`
- `quantlib.models._model`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
