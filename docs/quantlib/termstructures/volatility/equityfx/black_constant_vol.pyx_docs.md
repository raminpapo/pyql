# Documentation: black_constant_vol.pyx

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/black_constant_vol.pyx`
- **Size:** 2,885 bytes (80 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """
    Constant Black volatility, no time-strike dependence

    This class implements the BlackVolatilityTermStructure
    interface for a constant Black volatility (no time/strike
    dependence)

    Parameters
    ----------
    reference_date : :obj:`Date`
    calendar : :obj:`Calendar`
    volatility : float or :obj:`Quote`
    day_counter: :obj:`DayCounter`
    settlement_days: Natural

    """

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 80

## Source Code

```cython
from cython.operator cimport dereference as deref

from quantlib.handle cimport shared_ptr
from quantlib.time.calendar cimport Calendar
from quantlib.time.date cimport Date
from quantlib.time.daycounter cimport DayCounter
from quantlib.types cimport Natural
from .black_vol_term_structure cimport BlackVolatilityTermStructure
from quantlib.quote cimport Quote
from . cimport _black_vol_term_structure as _bvts
from . cimport _black_constant_vol as _bcv
from ..._vol_term_structure cimport VolatilityTermStructure


cdef class BlackConstantVol(BlackVolatilityTermStructure):
    """
    Constant Black volatility, no time-strike dependence

    This class implements the BlackVolatilityTermStructure
    interface for a constant Black volatility (no time/strike
    dependence)

    Parameters
    ----------
    reference_date : :obj:`Date`
    calendar : :obj:`Calendar`
    volatility : float or :obj:`Quote`
    day_counter: :obj:`DayCounter`
    settlement_days: Natural

    """

    def __init__(self,
                 Date reference_date,
                 Calendar calendar not None,
                 volatility,
                 DayCounter daycounter not None,
                 settlement_days=None
    ):
        if reference_date is None and settlement_days is None:
            raise ValueError("Exactly one of reference_date or settlement_days needs to be defined")
        if reference_date is not None:
            if isinstance(volatility, Quote):
                self._thisptr.reset(
                    new _bcv.BlackConstantVol(
                        reference_date._thisptr,
                        calendar._thisptr,
                        (<Quote>volatility).handle(),
                        deref(daycounter._thisptr)
                    )
                )
            elif isinstance(volatility, float):
                self._thisptr.reset(
                    new _bcv.BlackConstantVol(
                        reference_date._thisptr,
                        calendar._thisptr,
                        <double>volatility,
                        deref(daycounter._thisptr)
                    )
                )
        else:
            if isinstance(volatility, Quote):
                self._thisptr.reset(
                    new _bcv.BlackConstantVol(
                        <Natural>settlement_days,
                        calendar._thisptr,
                        (<Quote>volatility).handle(),
                        deref(daycounter._thisptr)
                    )
                )
            elif isinstance(volatility, float):
                self._thisptr.reset(
                    new _bcv.BlackConstantVol(
                        <Natural>settlement_days,
                        calendar._thisptr,
                        <double>volatility,
                        deref(daycounter._thisptr)
                    )
                )

```

## Detailed Analysis

### Classes Defined

- `BlackConstantVol`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `black_constant_vol.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..._vol_term_structure`
- `.black_vol_term_structure`
- `BlackVolatilityTermStructure`
- `Calendar`
- `Date`
- `DayCounter`
- `Natural`
- `Quote`
- `VolatilityTermStructure`
- `_black_constant_vol`
- `_black_vol_term_structure`
- `cython.operator`
- `dereference`
- `quantlib.handle`

---
*Generated: 2025-11-18 08:04:21*
