# Documentation: _vanillaoption.pxd

## File Metadata

- **Path:** `quantlib/instruments/_vanillaoption.pxd`
- **Size:** 1,290 bytes (34 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 34

## Source Code

```cython
from quantlib.types cimport Real, Size, Volatility
from ._oneassetoption cimport OneAssetOption
from ._dividendschedule cimport DividendSchedule
from .._payoffs cimport StrikedTypePayoff
from .._exercise cimport Exercise

from quantlib.processes._black_scholes_process cimport GeneralizedBlackScholesProcess
from quantlib.handle cimport shared_ptr

cdef extern from 'ql/instruments/vanillaoption.hpp' namespace 'QuantLib' nogil:

    cdef cppclass VanillaOption(OneAssetOption):
        VanillaOption(
            shared_ptr[StrikedTypePayoff]& payoff,
            shared_ptr[Exercise]& exercise
        )
        Volatility impliedVolatility(
                Real price,
                shared_ptr[GeneralizedBlackScholesProcess]& process,
                Real accuracy, # 1.0e-4
                Size maxEvaluations, #100
                Volatility minVol, # 1.0e-7
                Volatility maxVol # 4.0
        ) except +
        Volatility impliedVolatility(
                Real price,
                shared_ptr[GeneralizedBlackScholesProcess]& process,
                DividendSchedule dividends,
                Real accuracy, # 1.0e-4
                Size maxEvaluations, #100
                Volatility minVol, # 1.0e-7
                Volatility maxVol # 4.0
        ) except +

```

## Detailed Analysis

### Classes Defined

- `VanillaOption`

## Keywords Extracted

3 keywords identified (see `_vanillaoption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._exercise`
- `.._payoffs`
- `._dividendschedule`
- `._oneassetoption`
- `DividendSchedule`
- `Exercise`
- `GeneralizedBlackScholesProcess`
- `OneAssetOption`
- `Real`
- `StrikedTypePayoff`
- `quantlib.handle`
- `quantlib.processes._black_scholes_process`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
