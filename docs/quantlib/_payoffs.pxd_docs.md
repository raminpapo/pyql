# Documentation: _payoffs.pxd

## File Metadata

- **Path:** `quantlib/_payoffs.pxd`
- **Size:** 828 bytes (29 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 5
- Functions/Methods: 7
- Lines of code: 29

## Source Code

```cython
from quantlib.types cimport Real
from libcpp.string cimport string

from .option cimport OptionType


cdef extern from 'ql/payoff.hpp' namespace 'QuantLib' nogil:

    cdef cppclass Payoff:
        string name()
        string description()
        Real operator()(Real price)

cdef extern from 'ql/instruments/payoffs.hpp' namespace 'QuantLib' nogil:

    cdef cppclass TypePayoff(Payoff):
        TypePayoff(OptionType type)
        OptionType optionType()

    cdef cppclass StrikedTypePayoff(TypePayoff):
        StrikedTypePayoff(OptionType type, Real strike)
        Real strike()

    cdef cppclass PlainVanillaPayoff(StrikedTypePayoff):
        PlainVanillaPayoff(OptionType type, Real strike)

    cdef cppclass PercentageStrikePayoff(StrikedTypePayoff):
        PercentageStrikePayoff(OptionType type, Real moneyness)

```

## Detailed Analysis

### Classes Defined

- `Payoff`
- `TypePayoff`
- `StrikedTypePayoff`
- `PlainVanillaPayoff`
- `PercentageStrikePayoff`

## Keywords Extracted

7 keywords identified (see `_payoffs.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.option`
- `OptionType`
- `Real`
- `libcpp.string`
- `quantlib.types`
- `string`

---
*Generated: 2025-11-18 08:04:21*
