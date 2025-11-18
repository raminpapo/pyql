# Documentation: piecewise_zero_inflation_curve.pyx

## File Metadata

- **Path:** `quantlib/termstructures/inflation/piecewise_zero_inflation_curve.pyx`
- **Size:** 2,621 bytes (70 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 70

## Source Code

```cython
from quantlib.types cimport Real
from libcpp.vector cimport vector
from cython.operator cimport dereference as deref
from quantlib.handle cimport shared_ptr

from quantlib.time._period cimport Frequency
from quantlib.time.date cimport Date
from quantlib.time.daycounter cimport DayCounter
from .inflation_helpers cimport ZeroCouponInflationSwapHelper
from .inflation_traits cimport ZeroInflationTraits
cimport quantlib.math._interpolations as intpl
cimport quantlib.termstructures._inflation_term_structure as _its
cimport quantlib.termstructures.inflation._piecewise_zero_inflation_curve as _pzic
from .seasonality cimport Seasonality

cdef class PiecewiseZeroInflationCurve(InterpolatedZeroInflationCurve):
    def __init__(self, Interpolator interpolator,
                 Date reference_date not None, Date base_date,
                 Frequency frequency,
                 DayCounter day_counter not None,
                 list instruments, Seasonality seasonality=Seasonality(),
                 Real accuracy=1e-12):

        cdef vector[shared_ptr[ZeroInflationTraits.helper]] instruments_cpp
        cdef object i

        for i in instruments:
            instruments_cpp.push_back((<ZeroCouponInflationSwapHelper?>i)._thisptr)

        self._trait = interpolator

        if interpolator == Interpolator.Linear:
            self._thisptr.reset(
                new _pzic.PiecewiseZeroInflationCurve[intpl.Linear](
                    reference_date._thisptr,
                    base_date._thisptr,
                    frequency,
                    deref(day_counter._thisptr),
                    instruments_cpp,
                    seasonality._thisptr,
                    accuracy
                )
            )


        elif interpolator == Interpolator.LogLinear:
            self._thisptr.reset(
                new _pzic.PiecewiseZeroInflationCurve[intpl.LogLinear](
                    reference_date._thisptr,
                    base_date._thisptr,
                    frequency,
                    deref(day_counter._thisptr),
                    instruments_cpp,
                    seasonality._thisptr,
                    accuracy
                )
            )
        else:
            self._thisptr.reset(
                new _pzic.PiecewiseZeroInflationCurve[intpl.BackwardFlat](
                    reference_date._thisptr,
                    base_date._thisptr,
                    frequency,
                    deref(day_counter._thisptr),
                    instruments_cpp,
                    seasonality._thisptr,
                    accuracy
                )
            )

```

## Detailed Analysis

### Classes Defined

- `PiecewiseZeroInflationCurve`

### Functions/Methods

- `__init__()`

## Keywords Extracted

5 keywords identified (see `piecewise_zero_inflation_curve.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.inflation_helpers`
- `.inflation_traits`
- `.seasonality`
- `Date`
- `DayCounter`
- `Frequency`
- `Real`
- `Seasonality`
- `ZeroCouponInflationSwapHelper`
- `ZeroInflationTraits`
- `cython.operator`
- `dereference`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.math._interpolations`

---
*Generated: 2025-11-18 08:04:21*
