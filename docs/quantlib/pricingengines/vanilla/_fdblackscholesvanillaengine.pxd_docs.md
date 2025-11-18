# Documentation: _fdblackscholesvanillaengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/_fdblackscholesvanillaengine.pxd`
- **Size:** 2,274 bytes (53 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 53

## Source Code

```cython
from libcpp cimport bool
from quantlib.handle cimport shared_ptr
from quantlib.types cimport Size, Real
from quantlib.instruments._vanillaoption cimport VanillaOption
from quantlib.instruments._dividendschedule cimport DividendSchedule
from quantlib.processes._black_scholes_process cimport GeneralizedBlackScholesProcess
from quantlib.methods.finitedifferences.solvers._fdmbackwardsolver cimport FdmSchemeDesc

cdef extern from 'ql/pricingengines/vanilla/fdblackscholesvanillaengine.hpp' namespace 'QuantLib::FdBlackScholesVanillaEngine':
    cdef enum CashDividendModel:
        Spot
        Escrowed

cdef extern from 'ql/pricingengines/vanilla/fdblackscholesvanillaengine.hpp' namespace 'QuantLib':

    cdef cppclass FdBlackScholesVanillaEngine(VanillaOption.engine):
        enum CashDividendModel:
            pass

        FdBlackScholesVanillaEngine(
            shared_ptr[GeneralizedBlackScholesProcess]&,
            Size tGrid, # = 100,
            Size xGrid, # = 100,
            Size dampingSteps, # = 0,
            const FdmSchemeDesc& schemeDesc, # = FdmSchemeDesc::Douglas(),
            bool localVol, # = false,
            Real illegalLocalVolOverwrite, # = -Null<Real>(),
            CashDividendModel cashDividendModel) # = Spot)

        FdBlackScholesVanillaEngine(
            shared_ptr[GeneralizedBlackScholesProcess]&,
            DividendSchedule dividends,
            Size tGrid, # = 100,
            Size xGrid, # = 100,
            Size dampingSteps, # = 0,
            const FdmSchemeDesc& schemeDesc, # = FdmSchemeDesc::Douglas(),
            bool localVol, # = false,
            Real illegalLocalVolOverwrite, # = -Null<Real>(),
            CashDividendModel cashDividendModel) # = Spot)

        # FdBlackScholesVanillaEngine(
        #     const shared_ptr[GeneralizedBlackScholesProcess]&,
        #     const shared_ptr[FdmQuantoHelper]& quantoHelper,
        #     Size tGrid, # = 100,
        #     Size xGrid, # = 100,
        #     Size dampingSteps, # = 0,
        #     const FdmSchemeDesc& schemeDesc, # = FdmSchemeDesc::Douglas(),
        #     bool localVol, # = false,
        #     Real illegalLocalVolOverwrite, # = -Null<Real>(),
        #     CashDividendModel cashDividendModel) # = Spot)

        void calculate()

```

## Detailed Analysis

### Classes Defined

- `FdBlackScholesVanillaEngine`

## Keywords Extracted

4 keywords identified (see `_fdblackscholesvanillaengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DividendSchedule`
- `FdmSchemeDesc`
- `GeneralizedBlackScholesProcess`
- `Size`
- `VanillaOption`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.instruments._dividendschedule`
- `quantlib.instruments._vanillaoption`
- `quantlib.methods.finitedifferences.solvers._fdmbackwardsolver`
- `quantlib.processes._black_scholes_process`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
