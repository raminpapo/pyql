# Documentation: _seasonality.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/_seasonality.pxd`
- **Size:** 1,656 bytes (49 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 49

## Source Code

```cython
"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.types cimport Rate

from libcpp cimport bool
from libcpp.vector cimport vector

from quantlib.time._date cimport Date
from quantlib.time._period cimport Frequency

from .._inflation_term_structure cimport InflationTermStructure

cdef extern from 'ql/termstructures/inflation/seasonality.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Seasonality:
        Seasonality()
        Rate correctZeroRate(Date &d,
                             Rate r,
                             InflationTermStructure& iTS)
        Rate correctYoYRate(Date &d,
                            Rate r,
                            InflationTermStructure& iTS)
        bool isConsistent(InflationTermStructure& iTS)

    cdef cppclass MultiplicativePriceSeasonality(Seasonality):
        MultiplicativePriceSeasonality()
        MultiplicativePriceSeasonality(Date& seasonalityBaseDate,
                                       Frequency frequency,
                                       vector[Rate] seasonalityFactors)

        void set(Date& seasonalityBaseDate,
            Frequency frequency,
            vector[Rate] seasonalityFactors)

        # inspectors
        Date seasonalityBaseDate()
        Frequency frequency()
        vector[Rate] seasonalityFactors()
        Rate seasonalityFactor(Date &d)

        bool isConsistent(InflationTermStructure& iTS)

```

## Detailed Analysis

### Classes Defined

- `Seasonality`
- `MultiplicativePriceSeasonality`

## Keywords Extracted

12 keywords identified (see `_seasonality.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._inflation_term_structure`
- `Date`
- `Frequency`
- `InflationTermStructure`
- `Rate`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.time._date`
- `quantlib.time._period`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
