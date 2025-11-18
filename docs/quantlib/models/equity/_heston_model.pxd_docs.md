# Documentation: _heston_model.pxd

## File Metadata

- **Path:** `quantlib/models/equity/_heston_model.pxd`
- **Size:** 1,699 bytes (54 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 54

## Source Code

```cython
include '../../types.pxi'

from libcpp.vector cimport vector

from quantlib.handle cimport Handle, shared_ptr

from quantlib.processes._heston_process cimport HestonProcess
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.termstructures.yields._flat_forward cimport (
    YieldTermStructure
)
from quantlib.models._calibration_helper cimport BlackCalibrationHelper, CalibrationErrorType
from .._model cimport CalibratedModel

cimport quantlib._quote as _qt
from quantlib.time._calendar cimport Calendar
from quantlib.time._period cimport Period

cdef extern from 'ql/models/equity/hestonmodelhelper.hpp' namespace 'QuantLib':

    cdef cppclass HestonModelHelper(BlackCalibrationHelper):

        HestonModelHelper(
            Period& maturity,
            Calendar& calendar,
            Real s0,
            Real strikePrice,
            Handle[_qt.Quote]& volatility,
            Handle[YieldTermStructure]& riskFreeRate,
            Handle[YieldTermStructure]& dividendYield,
            CalibrationErrorType errorType
        ) except +


cdef extern from 'ql/models/equity/hestonmodel.hpp' namespace 'QuantLib' nogil:

    cdef cppclass HestonModel(CalibratedModel):

        HestonModel() # fake empty constructor solving Cython dep. issue
        HestonModel(shared_ptr[HestonProcess]& process)

        shared_ptr[HestonProcess] process() except +

        #variance mean reversion level
        Real theta() except +
        #variance mean reversion speed
        Real kappa() except +
        # volatility of the volatility
        Real sigma() except +
        # correlation
        Real rho() except +
        # spot variance
        Real v0() except +

```

## Detailed Analysis

### Classes Defined

- `HestonModelHelper`
- `HestonModel`

## Keywords Extracted

4 keywords identified (see `_heston_model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._model`
- `BlackCalibrationHelper`
- `Calendar`
- `CalibratedModel`
- `Handle`
- `HestonProcess`
- `Period`
- `PricingEngine`
- `libcpp.vector`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.models._calibration_helper`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._heston_process`
- `quantlib.termstructures.yields._flat_forward`

---
*Generated: 2025-11-18 08:04:21*
