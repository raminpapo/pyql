# Documentation: _asian_options.pxd

## File Metadata

- **Path:** `quantlib/instruments/_asian_options.pxd`
- **Size:** 2,423 bytes (52 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 52

## Source Code

```cython
from quantlib.types cimport Real, Size
from libcpp.vector cimport vector

from quantlib.handle cimport shared_ptr
from quantlib.time._date cimport Date

from quantlib._exercise cimport Exercise
from ._oneassetoption cimport OneAssetOption
from quantlib._payoffs cimport StrikedTypePayoff

from .asian_options cimport AverageType

cdef extern from 'ql/instruments/asianoption.hpp' namespace 'QuantLib' nogil:
    # Continuous-averaging Asian option
    #    TODO add running average
    #    ingroup: instruments
    #
    cdef cppclass ContinuousAveragingAsianOption(OneAssetOption):

        ContinuousAveragingAsianOption(
                AverageType averageType,
                shared_ptr[StrikedTypePayoff]& payoff,
                shared_ptr[Exercise]& exercise) except +


    cdef cppclass DiscreteAveragingAsianOption(OneAssetOption):
        # Discrete-averaging Asian option
        #    ingroup: instruments
        #    This constructor takes the running sum or product of past fixings,
        #    depending on the average type.  The fixing dates passed here can be
        #    only the future ones.

        DiscreteAveragingAsianOption(AverageType averageType,
                                     Real runningAccumulator,
                                     Size pastFixings,
                                     vector[Date] fixingDates,
                                     shared_ptr[StrikedTypePayoff]& payoff,
                                     shared_ptr[Exercise]& exercise) except +

        # This constructor takes past fixings as a vector, defaulting to an empty
        #    vector representing an unseasoned option.  This constructor expects *all* fixing dates
        #    to be provided, including those in the past, and to be already sorted.  During the
        #    calculations, the option will compare them to the evaluation date to determine which
        #    are historic; it will then take as many values from allPastFixings as needed and ignore
        #    the others.  If not enough fixings are provided, it will raise an error.

        DiscreteAveragingAsianOption(AverageType averageType,
                                     vector[Date] fixingDates,
                                     shared_ptr[StrikedTypePayoff]& payoff,
                                     shared_ptr[Exercise]& exercise,
                                     vector[Real] allPastFixings) except +

```

## Detailed Analysis

### Classes Defined

- `ContinuousAveragingAsianOption`
- `DiscreteAveragingAsianOption`

## Keywords Extracted

5 keywords identified (see `_asian_options.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._oneassetoption`
- `.asian_options`
- `AverageType`
- `Date`
- `Exercise`
- `OneAssetOption`
- `Real`
- `StrikedTypePayoff`
- `allPastFixings`
- `libcpp.vector`
- `quantlib._exercise`
- `quantlib._payoffs`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
