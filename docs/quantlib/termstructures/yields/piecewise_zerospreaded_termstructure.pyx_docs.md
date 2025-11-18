# Documentation: piecewise_zerospreaded_termstructure.pyx

## File Metadata

- **Path:** `quantlib/termstructures/yields/piecewise_zerospreaded_termstructure.pyx`
- **Size:** 1,416 bytes (38 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 6
- Lines of code: 38

## Source Code

```cython
from cython.operator cimport dereference as deref
from libcpp.vector cimport vector
from quantlib.compounding cimport Compounding, Continuous
from quantlib.handle cimport Handle
from quantlib.time.daycounter cimport DayCounter
from quantlib.time.frequency cimport Frequency, NoFrequency
from quantlib.time._date cimport Date as QlDate
from quantlib.time.date cimport Date
from quantlib.quote cimport Quote
cimport quantlib._quote as _qt
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from . cimport _piecewise_zerospreaded_termstructure as _pzt

cdef class PiecewiseZeroSpreadedTermStructure(YieldTermStructure):
    def __init__(self, HandleYieldTermStructure h not None, list spreads, list dates,
                 Compounding comp=Continuous, Frequency freq=NoFrequency,
                 DayCounter dc not None=DayCounter()):
        cdef vector[Handle[_qt.Quote]] spreads_vec
        cdef vector[QlDate] dates_vec
        cdef Quote s
        cdef Date d
        for s in spreads:
            spreads_vec.push_back(s.handle())

        for d in dates:
            dates_vec.push_back((<Date?>d)._thisptr)

        self._thisptr.reset(
            new _pzt.PiecewiseZeroSpreadedTermStructure(
                h.handle,
                spreads_vec,
                dates_vec,
                comp,
                freq,
                deref(dc._thisptr)
            )
        )

```

## Detailed Analysis

### Classes Defined

- `PiecewiseZeroSpreadedTermStructure`

### Functions/Methods

- `__init__()`

## Keywords Extracted

6 keywords identified (see `piecewise_zerospreaded_termstructure.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Compounding`
- `Date`
- `DayCounter`
- `Frequency`
- `Handle`
- `HandleYieldTermStructure`
- `Quote`
- `_piecewise_zerospreaded_termstructure`
- `cython.operator`
- `dereference`
- `libcpp.vector`
- `quantlib._quote`
- `quantlib.compounding`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
