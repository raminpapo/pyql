# Documentation: _bondforward.pxd

## File Metadata

- **Path:** `quantlib/instruments/_bondforward.pxd`
- **Size:** 1,225 bytes (32 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 32

## Source Code

```cython
from quantlib.types cimport Natural, Real

from quantlib.time._date cimport Date
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from ._bond cimport Bond
from ._forward cimport Forward
from quantlib.handle cimport shared_ptr, Handle
from quantlib.position cimport Position

cdef extern from "ql/instruments/bondforward.hpp" namespace "QuantLib" nogil:

    cdef cppclass BondForward(Forward):
         BondForward(
            const Date& valueDate,
            const Date& maturityDate,
            Position type,
            Real strike,
            Natural settlementDays,
            const DayCounter& dayCounter,
            const Calendar& calendar,
            BusinessDayConvention businessDayConvention,
            const shared_ptr[Bond]& bond,
            const Handle[YieldTermStructure]& discountCurve, # = Handle[YieldTermStructure](),
            const Handle[YieldTermStructure]& incomeDiscountCurve) # = Handle[YieldTermStructure]())

         Real forwardPrice() const

         Real cleanForwardPrice() const

```

## Detailed Analysis

### Classes Defined

- `BondForward`

## Keywords Extracted

3 keywords identified (see `_bondforward.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._bond`
- `._forward`
- `Bond`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Forward`
- `Natural`
- `Position`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.position`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._calendar`

---
*Generated: 2025-11-18 08:04:21*
