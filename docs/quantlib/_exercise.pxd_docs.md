# Documentation: _exercise.pxd

## File Metadata

- **Path:** `quantlib/_exercise.pxd`
- **Size:** 1,018 bytes (31 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 5
- Functions/Methods: 6
- Lines of code: 31

## Source Code

```cython
from libcpp cimport bool
from libcpp.vector cimport vector

from quantlib.time._date cimport Date
from .exercise cimport Type

cdef extern from 'ql/exercise.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Exercise:
        Exercise(Type type)
        Type type()
        const vector[Date]& dates()
        Date lastDate() const

    cdef cppclass EarlyExercise(Exercise):
        EarlyExercise(Type type)
        EarlyExercise(Type type, payoffAtExpiry)

    cdef cppclass AmericanExercise(EarlyExercise):
        AmericanExercise(Date& earliestDate, Date& latestDate) except +
        AmericanExercise(Date& earliestDate, Date& latestDate, bool payoffAtExpiry)
        AmericanExercise(Date& latestDate, bool payoffAtExpiry)
        AmericanExercise(Date& latestDate)

    cdef cppclass BermudanExercise(EarlyExercise):
        BermudanExercise(vector[Date]& dates)
        BermudanExercise(vector[Date]& dates, payoffAtExpiry)

    cdef cppclass EuropeanExercise(Exercise):
        EuropeanExercise(Date& date)

```

## Detailed Analysis

### Classes Defined

- `Exercise`
- `EarlyExercise`
- `AmericanExercise`
- `BermudanExercise`
- `EuropeanExercise`

## Keywords Extracted

7 keywords identified (see `_exercise.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.exercise`
- `Date`
- `Type`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.time._date`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
