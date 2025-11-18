# Documentation: interest_rate.pyx

## File Metadata

- **Path:** `quantlib/interest_rate.pyx`
- **Size:** 3,023 bytes (93 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """ This class encapsulate the interest rate compounding algebra.

    It manages day-counting conventions, compounding conventions,
    conversion between different conventions, discount/compound factor
    calculations, and implied/equivalent rate calculations.

    """

**Code Statistics:**
- Classes: 2
- Functions/Methods: 15
- Lines of code: 93

## Source Code

```cython
# Copyright (C) 2011, Enthought Inc
# Copyright (C) 2011, Patrick Henaff
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.  See the license for more details.

include 'types.pxi'

from cython.operator cimport dereference as deref

from quantlib.handle cimport shared_ptr

from quantlib.time.daycounter cimport DayCounter
cimport quantlib.time._daycounter as _daycounter
from quantlib.compounding cimport Compounding
from quantlib.time.frequency cimport Frequency

cdef class InterestRate:
    """ This class encapsulate the interest rate compounding algebra.

    It manages day-counting conventions, compounding conventions,
    conversion between different conventions, discount/compound factor
    calculations, and implied/equivalent rate calculations.

    """

    def __init__(self, double rate, DayCounter dc not None, Compounding compounding,
                 int frequency):

        self._thisptr = _ir.InterestRate(
            <Rate>rate, deref(dc._thisptr), compounding,
            <_ir.Frequency>frequency
        )


    property rate:
        def __get__(self):
            return self._thisptr.rate()

    property compounding:
        def __get__(self):
            return self._thisptr.compounding()

    def __float__(self):
        return self._thisptr.rate()

    property frequency:
        """ Returns the frequency used for computation.

        If the Frequency does not make sense, it returns NoFrequency.
        Frequency only make sense when compounding is Compounded or
        SimpleThenCompounded.

        """
        def __get__(self):
            return self._thisptr.frequency()


    property day_counter:
        def __get__(self):
            cdef DayCounter dc = DayCounter.__new__(DayCounter)
            dc._thisptr = new _daycounter.DayCounter(self._thisptr.dayCounter())
            return dc

    def __repr__(self):
        cdef _ir.stringstream ss
        ss << self._thisptr
        return ss.str().decode()

    def compound_factor(self, Time t):
        return self._thisptr.compoundFactor(t)

    def implied_rate(self, Real compound,
                     DayCounter result_dc not None,
                     Compounding comp,
                     Frequency freq,
                     Time t):
        cdef InterestRate r = InterestRate.__new__(InterestRate)
        r._thisptr = self._thisptr.impliedRate(compound,
                                               deref(result_dc._thisptr),
                                               comp,
                                               freq,
                                               t)
        return r

    def equivalent_rate(self, Compounding comp,
                        Frequency freq,
                        Time t):
        cdef InterestRate r = InterestRate.__new__(InterestRate)
        r._thisptr = self._thisptr.equivalentRate(comp, freq, t)
        return r

```

## Detailed Analysis

### Classes Defined

- `InterestRate`

### Functions/Methods

- `__init__()`
- `__get__()`
- `__get__()`
- `__float__()`
- `__get__()`
- `__get__()`
- `__repr__()`
- `compound_factor()`
- `implied_rate()`
- `equivalent_rate()`

## Keywords Extracted

20 keywords identified (see `interest_rate.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Compounding`
- `DayCounter`
- `Frequency`
- `cython.operator`
- `dereference`
- `quantlib.compounding`
- `quantlib.handle`
- `quantlib.time._daycounter`
- `quantlib.time.daycounter`
- `quantlib.time.frequency`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
