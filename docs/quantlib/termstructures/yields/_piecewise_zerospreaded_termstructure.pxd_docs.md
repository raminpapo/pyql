# Documentation: _piecewise_zerospreaded_termstructure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_piecewise_zerospreaded_termstructure.pxd`
- **Size:** 1,110 bytes (23 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 23

## Source Code

```cython
from libcpp.vector cimport vector
from quantlib.handle cimport Handle
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time.frequency cimport Frequency

from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib._quote cimport Quote
from quantlib.math._interpolations cimport Linear
from quantlib.compounding cimport Compounding

cdef extern from 'ql/termstructures/yield/piecewisezerospreadedtermstructure.hpp' namespace 'QuantLib':
    cdef cppclass InterpolatedPiecewiseZeroSpreadedTermStructure[I](YieldTermStructure):
        InterpolatedPiecewiseZeroSpreadedTermStructure(
            const Handle[YieldTermStructure]&,
            const vector[Handle[Quote]]& spreads,
            const vector[Date]& dates,
            Compounding comp, # = Continuous,
            Frequency freq, # = NoFrequency,
            const DayCounter& dc), # = DayCounter(),
            #const Interpolator& factory) # = Interpolator())
    ctypedef InterpolatedPiecewiseZeroSpreadedTermStructure[Linear] PiecewiseZeroSpreadedTermStructure

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `_piecewise_zerospreaded_termstructure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Compounding`
- `Date`
- `DayCounter`
- `Frequency`
- `Handle`
- `Linear`
- `Quote`
- `YieldTermStructure`
- `libcpp.vector`
- `quantlib._quote`
- `quantlib.compounding`
- `quantlib.handle`
- `quantlib.math._interpolations`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._date`

---
*Generated: 2025-11-18 08:04:21*
