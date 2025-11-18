# Documentation: _zero_spreaded_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_zero_spreaded_term_structure.pxd`
- **Size:** 837 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 20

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

cdef extern from 'ql/termstructures/yield/zerospreadedtermstructure.hpp' namespace 'QuantLib':
    cdef cppclass ZeroSpreadedTermStructure(YieldTermStructure):
        ZeroSpreadedTermStructure(
            const Handle[YieldTermStructure]&,
            Handle[Quote]& spread,
            Compounding comp, # = Continuous,
            Frequency freq, # = NoFrequency,
            const DayCounter& dc), # = DayCounter(),

```

## Detailed Analysis

### Classes Defined

- `ZeroSpreadedTermStructure`

## Keywords Extracted

3 keywords identified (see `_zero_spreaded_term_structure.pxd_kw.md`)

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
