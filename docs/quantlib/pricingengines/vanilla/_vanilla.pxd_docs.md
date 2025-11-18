# Documentation: _vanilla.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/_vanilla.pxd`
- **Size:** 4,736 bytes (128 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 10
- Functions/Methods: 17
- Lines of code: 128

## Source Code

```cython
include '../../types.pxi'

from libcpp cimport bool
from libcpp.vector cimport vector

from quantlib.handle cimport shared_ptr
from quantlib.instruments._dividendschedule cimport DividendSchedule
from quantlib.processes._black_scholes_process cimport GeneralizedBlackScholesProcess
from quantlib.models.shortrate.onefactormodels._hullwhite cimport HullWhite
from quantlib.processes._hullwhite_process cimport HullWhiteProcess
from quantlib.models.equity._heston_model cimport HestonModel
from quantlib.models.equity._bates_model cimport (BatesModel, BatesDetJumpModel, BatesDoubleExpModel, BatesDoubleExpDetJumpModel)

from quantlib.pricingengines._pricing_engine cimport PricingEngine
from ._analytic_heston_engine cimport AnalyticHestonEngine
from quantlib.methods.finitedifferences.solvers._fdmbackwardsolver cimport FdmSchemeDesc

cdef extern from 'ql/pricingengines/vanilla/analyticeuropeanengine.hpp' namespace 'QuantLib':

    cdef cppclass AnalyticEuropeanEngine(PricingEngine):
        AnalyticEuropeanEngine(
            shared_ptr[GeneralizedBlackScholesProcess]& process
        )

cdef extern from 'ql/pricingengines/vanilla/baroneadesiwhaleyengine.hpp' namespace 'QuantLib':

    cdef cppclass BaroneAdesiWhaleyApproximationEngine(PricingEngine):
        BaroneAdesiWhaleyApproximationEngine(
            shared_ptr[GeneralizedBlackScholesProcess]& process
        )


cdef extern from 'ql/pricingengines/vanilla/analyticbsmhullwhiteengine.hpp' namespace 'QuantLib':

    cdef cppclass AnalyticBSMHullWhiteEngine(PricingEngine):
        AnalyticBSMHullWhiteEngine(
            Real equity_short_rate_correlation,
            shared_ptr[GeneralizedBlackScholesProcess]& process,
            shared_ptr[HullWhite]& hw_model)

cdef extern from 'ql/pricingengines/vanilla/analytichestonhullwhiteengine.hpp' namespace 'QuantLib':

    cdef cppclass AnalyticHestonHullWhiteEngine(PricingEngine):
        AnalyticHestonHullWhiteEngine(
            shared_ptr[HestonModel]& heston_model,
            shared_ptr[HullWhite]& hw_model,
            Size integrationOrder
        )

cdef extern from 'ql/pricingengines/vanilla/fdhestonhullwhitevanillaengine.hpp' namespace 'QuantLib':

    cdef cppclass FdHestonHullWhiteVanillaEngine(PricingEngine):
        FdHestonHullWhiteVanillaEngine(
            shared_ptr[HestonModel]& heston_model,
            shared_ptr[HullWhiteProcess]& hw_process,
            Real corrEquityShortRate,
            Size tGrid, Size xGrid,
            Size vGrid, Size rGrid,
            Size dampingSteps,
            bool controlVariate,
            FdmSchemeDesc& schemeDesc
        )

        FdHestonHullWhiteVanillaEngine(
            shared_ptr[HestonModel]& heston_model,
            shared_ptr[HullWhiteProcess]& hw_process,
            DividendSchedule dividends,
            Real corrEquityShortRate,
            Size tGrid, Size xGrid,
            Size vGrid, Size rGrid,
            Size dampingSteps,
            bool controlVariate,
            FdmSchemeDesc& schemeDesc
        )

        void enableMultipleStrikesCaching(vector[double]&)


cdef extern from 'ql/pricingengines/vanilla/batesengine.hpp' namespace 'QuantLib':

    cdef cppclass BatesEngine(AnalyticHestonEngine):
        BatesEngine(
            shared_ptr[BatesModel]& model,
            Size integrationOrder
        )

    cdef cppclass BatesDetJumpEngine(BatesEngine):
        BatesDetJumpEngine(
            shared_ptr[BatesDetJumpModel]& model,
            Size integrationOrder
        )
        BatesDetJumpEngine(
            shared_ptr[BatesDetJumpModel]& model,
            Real relTolerance,
            Size integrationOrder
        )

    cdef cppclass BatesDoubleExpEngine(AnalyticHestonEngine):
        BatesDoubleExpEngine(
            shared_ptr[BatesDoubleExpModel]& model,
            Size integrationOrder
        )
        BatesDoubleExpEngine(
            shared_ptr[BatesDoubleExpModel]& model,
            Real relTolerance,
            Size integrationOrder
        )

    cdef cppclass BatesDoubleExpDetJumpEngine(BatesDoubleExpEngine):
        BatesDoubleExpDetJumpEngine(
            shared_ptr[BatesDoubleExpDetJumpModel]& model,
            Size integrationOrder
        )
        BatesDoubleExpDetJumpEngine(
            shared_ptr[BatesDoubleExpDetJumpModel]& model,
            Real relTolerance,
            Size integrationOrder
        )

cdef extern from 'ql/pricingengines/vanilla/analyticdividendeuropeanengine.hpp' namespace 'QuantLib':

    cdef cppclass AnalyticDividendEuropeanEngine(PricingEngine):
        AnalyticDividendEuropeanEngine(
            shared_ptr[GeneralizedBlackScholesProcess]& process,
            DividendSchedule dividends
        )
        void calculate()

```

## Detailed Analysis

### Classes Defined

- `AnalyticEuropeanEngine`
- `BaroneAdesiWhaleyApproximationEngine`
- `AnalyticBSMHullWhiteEngine`
- `AnalyticHestonHullWhiteEngine`
- `FdHestonHullWhiteVanillaEngine`
- `BatesEngine`
- `BatesDetJumpEngine`
- `BatesDoubleExpEngine`
- `BatesDoubleExpDetJumpEngine`
- `AnalyticDividendEuropeanEngine`

## Keywords Extracted

12 keywords identified (see `_vanilla.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._analytic_heston_engine`
- `AnalyticHestonEngine`
- `DividendSchedule`
- `FdmSchemeDesc`
- `GeneralizedBlackScholesProcess`
- `HestonModel`
- `HullWhite`
- `HullWhiteProcess`
- `PricingEngine`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.instruments._dividendschedule`
- `quantlib.methods.finitedifferences.solvers._fdmbackwardsolver`

---
*Generated: 2025-11-18 08:04:21*
