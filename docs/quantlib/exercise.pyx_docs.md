# Documentation: exercise.pyx

## File Metadata

- **Path:** `quantlib/exercise.pyx`
- **Size:** 3,062 bytes (105 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """Base exercise class

    Attributes
    ----------
    American
    Bermudan
    European
    """

**Code Statistics:**
- Classes: 5
- Functions/Methods: 14
- Lines of code: 105

## Source Code

```cython
from cython.operator cimport dereference as deref, preincrement as preinc
from libcpp cimport bool
from libcpp.vector cimport vector
from quantlib.handle cimport shared_ptr
from quantlib.time.date cimport Date, _pydate_from_qldate
from quantlib.time._date cimport Date as QlDate

cdef class Exercise:
    """Base exercise class

    Attributes
    ----------
    American
    Bermudan
    European
    """


    American = Type.American
    Bermudan = Type.Bermudan
    European = Type.European

    def __str__(self):
        return "Exercise type: {}".format(self.type.name)

    @property
    def last_date(self):
        return _pydate_from_qldate(self._thisptr.get().lastDate())

    def dates(self):
        """ all exercise dates"""
        cdef vector[QlDate].const_iterator it = self._thisptr.get().dates().const_begin()
        cdef list r = []
        while it != self._thisptr.get().dates().end():
            r.append(_pydate_from_qldate(deref(it)))
            preinc(it)

    @property
    def type(self):
       return self._thisptr.get().type()

cdef class EuropeanExercise(Exercise):
    """European exercise

    A European option can only be exercised at one (expiry) date.
    """

    def __init__(self, Date exercise_date not None):
        self._thisptr.reset(
            new _exercise.EuropeanExercise(
                exercise_date._thisptr
            )
        )

cdef class AmericanExercise(Exercise):
    """American exercise

    An American option can be exercised at any time between to
    predefined dates; the first date might be amitted, in which
    case the option can be exercied at any time before the expiry.

    Parameters
    ----------
    latest_exercise_date : :class:`~quantlib.time.date.Date`
       Latest exercise date for the option
    earliest_exercise_date : :class:`~quantlib.time.date.Date` | None
       Earliest exercise date for the option
    """

    def __init__(self, Date latest_exercise_date, Date earliest_exercise_date=None):
        if earliest_exercise_date is not None:
            self._thisptr = shared_ptr[_exercise.Exercise]( \
                new _exercise.AmericanExercise(
                    earliest_exercise_date._thisptr,
                    latest_exercise_date._thisptr
                )
            )
        else:
            self._thisptr = shared_ptr[_exercise.Exercise]( \
                new _exercise.AmericanExercise(
                    latest_exercise_date._thisptr
                )
            )


cdef class BermudanExercise(Exercise):
    """ Bermudan exercise

    A Bermudan option can only be exercised at a set of fixed dates.

    Parameters
    ----------
    dates : list of exercise dates
    payoff_at_expiry : bool
    """

    def __init__(self, list dates, bool payoff_at_expiry=False):
        cdef vector[QlDate] c_dates
        for d in dates:
            c_dates.push_back((<Date?>d)._thisptr)
        self._thisptr.reset(
            new _exercise.BermudanExercise(c_dates,
                                           payoff_at_expiry)
        )

```

## Detailed Analysis

### Classes Defined

- `Exercise`
- `EuropeanExercise`
- `AmericanExercise`
- `BermudanExercise`

### Functions/Methods

- `__str__()`
- `last_date()`
- `dates()`
- `type()`
- `__init__()`
- `__init__()`
- `__init__()`

## Keywords Extracted

13 keywords identified (see `exercise.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.time.date`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
