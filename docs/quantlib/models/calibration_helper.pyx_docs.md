# Documentation: calibration_helper.pyx

## File Metadata

- **Path:** `quantlib/models/calibration_helper.pyx`
- **Size:** 1,587 bytes (45 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 9
- Lines of code: 45

## Source Code

```cython
# Copyright (C) 2015, Enthought Inc
# Copyright (C) 2015, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

from quantlib.types cimport Real, Size, Volatility
from quantlib.handle cimport shared_ptr

from quantlib.pricingengines.engine cimport PricingEngine
globals().update(getattr(CalibrationErrorType, "__members__"))

cdef class BlackCalibrationHelper:

    def __init__(self):
        raise ValueError('Cannot instantiate a CalibrationHelper')

    cdef inline _ch.BlackCalibrationHelper* as_ptr(self):
        return (<_ch.BlackCalibrationHelper*>self._thisptr.get())

    def set_pricing_engine(self, PricingEngine engine):
        self.as_ptr().setPricingEngine(engine._thisptr)


    def model_value(self):
        return self.as_ptr().modelValue()

    def black_price(self, double volatility):
        return self.as_ptr().blackPrice(volatility)

    def market_value(self):
        return self.as_ptr().marketValue()

    def calibration_error(self):
        return self.as_ptr().calibrationError()

    def impliedVolatility(self, Real targetValue,
                          Real accuracy, Size maxEvaluations,
                          Volatility minVol, Volatility maxVol):

        return self.as_ptr().impliedVolatility(targetValue,
                                                     accuracy, maxEvaluations,
                                                     minVol, maxVol)

```

## Detailed Analysis

### Classes Defined

- `BlackCalibrationHelper`

### Functions/Methods

- `__init__()`
- `set_pricing_engine()`
- `model_value()`
- `black_price()`
- `market_value()`
- `calibration_error()`
- `impliedVolatility()`

## Keywords Extracted

18 keywords identified (see `calibration_helper.pyx_kw.md`)

## Related Files

**Imported modules:**

- `PricingEngine`
- `Real`
- `quantlib.handle`
- `quantlib.pricingengines.engine`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
