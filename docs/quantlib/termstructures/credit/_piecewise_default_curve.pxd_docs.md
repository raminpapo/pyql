# Documentation: _piecewise_default_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/credit/_piecewise_default_curve.pxd`
- **Size:** 1,988 bytes (58 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 7
- Functions/Methods: 10
- Lines of code: 58

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../../types.pxi'

from libcpp.vector cimport vector

from quantlib.handle cimport shared_ptr
from quantlib.termstructures.credit._credit_helpers cimport DefaultProbabilityHelper
from quantlib.termstructures._default_term_structure cimport DefaultProbabilityTermStructure
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar

cdef extern from 'ql/termstructures/credit/probabilitytraits.hpp' namespace 'QuantLib':

    cdef cppclass HazardRate:
        pass

    cdef cppclass SurvivalProbability:
        pass

    cdef cppclass DefaultDensity:
        pass

cdef extern from 'ql/math/interpolations/all.hpp' namespace 'QuantLib':
    cdef cppclass Linear:
        pass

    cdef cppclass LogLinear:
        pass

    cdef cppclass BackwardFlat:
        pass



cdef extern from 'ql/termstructures/credit/piecewisedefaultcurve.hpp' namespace 'QuantLib':
    cdef cppclass PiecewiseDefaultCurve[T, I](DefaultProbabilityTermStructure):
        PiecewiseDefaultCurve(Date& referenceDate,
                              vector[shared_ptr[DefaultProbabilityHelper]]& instruments,
                              DayCounter& dayCounter,
                              Real accuracy) except +
        PiecewiseDefaultCurve(Natural settlementDays,
                              Calendar& calendar,
                              vector[shared_ptr[DefaultProbabilityHelper]]& instruments,
                              DayCounter& dayCounter,
                              Real accuracy) except +
        vector[Time]& times() except +
        vector[Date]& dates() except +
        vector[Real]& data() except +

```

## Detailed Analysis

### Classes Defined

- `HazardRate`
- `SurvivalProbability`
- `DefaultDensity`
- `Linear`
- `LogLinear`
- `BackwardFlat`

## Keywords Extracted

17 keywords identified (see `_piecewise_default_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `DayCounter`
- `DefaultProbabilityHelper`
- `DefaultProbabilityTermStructure`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.termstructures._default_term_structure`
- `quantlib.termstructures.credit._credit_helpers`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
