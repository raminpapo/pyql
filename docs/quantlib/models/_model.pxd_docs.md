# Documentation: _model.pxd

## File Metadata

- **Path:** `quantlib/models/_model.pxd`
- **Size:** 1,800 bytes (41 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 4
- Functions/Methods: 5
- Lines of code: 41

## Source Code

```cython
from libcpp cimport bool
from libcpp.vector cimport vector
from quantlib.types cimport DiscountFactor, Real, Size, Time

from quantlib.handle cimport shared_ptr, Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.option cimport OptionType
from quantlib._numericalmethod cimport Lattice
from quantlib._time_grid cimport TimeGrid
from quantlib.math._optimization cimport Constraint, EndCriteria, OptimizationMethod
from quantlib.math._array cimport Array
from ._calibration_helper cimport CalibrationHelper

cdef extern from 'ql/models/model.hpp' namespace 'QuantLib' nogil:

    cdef cppclass CalibratedModel:
        void calibrate(
                const vector[shared_ptr[CalibrationHelper]]&,
                OptimizationMethod& method,
                const EndCriteria& endCriteria,
                const Constraint& constraint,# = Constraint(),
                const vector[Real]& weights, # = std::vector<Real>(),
                const vector[bool]& fixParameters # = std::vector<bool>());
            )
        Array& params()
        void setParams(Array& params)

    cdef cppclass TermStructureConsistentModel:
        TermStructureConsistentModel(Handle[YieldTermStructure] termstructure)
        const Handle[YieldTermStructure] termStructure() const

    cdef cppclass AffineModel:
        DiscountFactor discount(Time t)
        Real discountBond(Time now, Time maturity, Array factors)
        Real discountBondOption(OptionType type, Real strike, Time maturity, Time bondMaturity)
        #Real discountBondOption(OptionType type, Real strike, Time maturity, Time bondStart, Time bondMaturity)

    cdef cppclass ShortRateModel(CalibratedModel):
        ShortRateModel(Size nArguments)
        shared_ptr[Lattice] tree(const TimeGrid&)

```

## Detailed Analysis

### Classes Defined

- `CalibratedModel`
- `TermStructureConsistentModel`
- `AffineModel`
- `ShortRateModel`

## Keywords Extracted

6 keywords identified (see `_model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._calibration_helper`
- `Array`
- `CalibrationHelper`
- `Constraint`
- `DiscountFactor`
- `Lattice`
- `OptionType`
- `TimeGrid`
- `YieldTermStructure`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib._numericalmethod`
- `quantlib._time_grid`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
