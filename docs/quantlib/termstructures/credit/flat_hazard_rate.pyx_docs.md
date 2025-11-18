# Documentation: flat_hazard_rate.pyx

## File Metadata

- **Path:** `quantlib/termstructures/credit/flat_hazard_rate.pyx`
- **Size:** 3,370 bytes (81 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """Flat hazard rate curve

        Parameters
        ----------

        settlement_days : int
            number of days from evaluation date
        calendar: :class:`~quantlib.time.calendar.Calendar`
            calendar used to compute the reference date
        hazard_rate: float or :class:`~quantlib.quote.Quote`
            the flat hazard rate
        day_counter: :class:`~quantlib.time.daycounter.DayCounter`
            DayCounter for the curve

        """

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 81

## Source Code

```cython
include '../../types.pxi'

from cython.operator cimport dereference as deref
from quantlib.handle cimport shared_ptr

from quantlib.termstructures.default_term_structure cimport DefaultProbabilityTermStructure

cimport quantlib.termstructures.credit._flat_hazardrate as _fhr
cimport quantlib.termstructures._default_term_structure as _dts
from quantlib.time.date cimport Date
from quantlib.time.daycounter cimport DayCounter
from quantlib.time.calendar cimport Calendar
cimport quantlib._quote as _qt
from quantlib.quote cimport Quote

cdef class FlatHazardRate(DefaultProbabilityTermStructure):
    """Flat hazard rate curve

        Parameters
        ----------

        settlement_days : int
            number of days from evaluation date
        calendar: :class:`~quantlib.time.calendar.Calendar`
            calendar used to compute the reference date
        hazard_rate: float or :class:`~quantlib.quote.Quote`
            the flat hazard rate
        day_counter: :class:`~quantlib.time.daycounter.DayCounter`
            DayCounter for the curve

        """
    def __init__(self, int settlement_days,  Calendar calendar not None,
                 hazard_rate, DayCounter day_counter not None):
        if isinstance(hazard_rate, float):
            self._thisptr = shared_ptr[_dts.DefaultProbabilityTermStructure](
                new _fhr.FlatHazardRate(settlement_days,
                                        calendar._thisptr,
                                        <Rate>hazard_rate,
                                        deref(day_counter._thisptr)))
        elif isinstance(hazard_rate, Quote):
            self._thisptr = shared_ptr[_dts.DefaultProbabilityTermStructure](
                new _fhr.FlatHazardRate(
                    settlement_days,
                    calendar._thisptr,
                    (<Quote>hazard_rate).handle(),
                    deref(day_counter._thisptr)))
        else:
            raise TypeError("hazard_rate needs to be a float or a Quote")

    @classmethod
    def from_reference_date(cls, Date reference_date not None, hazard_rate,
                            DayCounter day_counter not None):
        """Alternative constructor for FlatHazardRate

        Parameters
        ----------

        reference_date : :class:`~quantlib.time.date.Date`
            reference date for the curve
        hazard_rate: float or :class:`~quantlib.quote.Quote`
            the flat hazard rate
        day_counter: :class:`~quantlib.time.daycounter.DayCounter`
            DayCounter for the curve
        """

        cdef FlatHazardRate instance = cls.__new__(cls)
        if isinstance(hazard_rate, float):
            instance._thisptr =  shared_ptr[_dts.DefaultProbabilityTermStructure](
                new _fhr.FlatHazardRate(reference_date._thisptr,
                                        <Rate>hazard_rate,
                                        deref(day_counter._thisptr)))
        elif isinstance(hazard_rate, Quote):
             instance._thisptr =  shared_ptr[_dts.DefaultProbabilityTermStructure](
                new _fhr.FlatHazardRate(
                    reference_date._thisptr,
                    ((<Quote>hazard_rate).handle()),
                    deref(day_counter._thisptr)))
        else:
            raise TypeError("hazard_rate needs to be a float or a Quote")
        return instance

```

## Detailed Analysis

### Classes Defined

- `FlatHazardRate`

### Functions/Methods

- `__init__()`
- `from_reference_date()`

## Keywords Extracted

4 keywords identified (see `flat_hazard_rate.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `DayCounter`
- `DefaultProbabilityTermStructure`
- `Quote`
- `cython.operator`
- `dereference`
- `evaluation`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.quote`
- `quantlib.termstructures._default_term_structure`
- `quantlib.termstructures.credit._flat_hazardrate`
- `quantlib.termstructures.default_term_structure`
- `quantlib.time.calendar`

---
*Generated: 2025-11-18 08:04:21*
