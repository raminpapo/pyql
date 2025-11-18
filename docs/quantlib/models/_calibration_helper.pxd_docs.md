# Documentation: _calibration_helper.pxd

## File Metadata

- **Path:** `quantlib/models/_calibration_helper.pxd`
- **Size:** 1,460 bytes (42 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 5
- Lines of code: 42

## Source Code

```cython
from quantlib.types cimport Real, Size, Volatility
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.termstructures.volatility.volatilitytype cimport VolatilityType
from quantlib.handle cimport shared_ptr, Handle
from quantlib._quote cimport Quote

cdef extern from 'ql/models/calibrationhelper.hpp' namespace 'QuantLib':
    cdef cppclass CalibrationHelper:
        pass

    cdef cppclass BlackCalibrationHelper(CalibrationHelper):
        enum CalibrationErrorType:
            pass

        BlackCalibrationHelper(const Handle[Quote]& volatility,
                               CalibrationErrorType calibrationErrorType, #= RelativePriceError,
                               const VolatilityType type,# = ShiftedLognormal,
                               const Real shift) # = 0.0)

        Volatility impliedVolatility(
            Real targetValue,
            Real accuracy,
            Size maxEvaluation,
            Volatility minVol,
            Volatility maxVol) except +

        void setPricingEngine(shared_ptr[PricingEngine]& engine) except +

        Real blackPrice(Real volatility) except +

        Real marketValue() except +
        Real modelValue() except +
        Real calibrationError() except +


cdef extern from 'ql/models/calibrationhelper.hpp' namespace 'QuantLib::BlackCalibrationHelper':

    cdef enum CalibrationErrorType:
        RelativePriceError
        PriceError
        ImpliedVolError

```

## Detailed Analysis

### Classes Defined

- `CalibrationHelper`
- `BlackCalibrationHelper`

## Keywords Extracted

5 keywords identified (see `_calibration_helper.pxd_kw.md`)

## Related Files

**Imported modules:**

- `PricingEngine`
- `Quote`
- `Real`
- `VolatilityType`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.termstructures.volatility.volatilitytype`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
