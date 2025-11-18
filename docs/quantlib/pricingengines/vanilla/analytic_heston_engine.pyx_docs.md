# Documentation: analytic_heston_engine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/vanilla/analytic_heston_engine.pyx`
- **Size:** 1,595 bytes (44 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 12
- Lines of code: 44

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.types cimport Real, Size
from quantlib.models.equity.heston_model cimport HestonModel


cdef class Integration:

    @staticmethod
    def gaussLaguerre(Size integration_order=128):
        cdef Integration r = Integration.__new__(Integration)
        r.itg = new AHE.Integration(AHE.Integration.gaussLaguerre(integration_order))
        return r

    @staticmethod
    def gaussLegendre(Size integration_order=128):
        cdef Integration r = Integration.__new__(Integration)
        r.itg = new AHE.Integration(AHE.Integration.gaussLegendre(integration_order))
        return r

    @staticmethod
    def gaussChebyshev(Size integration_order=128):
        cdef Integration r = Integration.__new__(Integration)
        r.itg = new AHE.Integration(AHE.Integration.gaussChebyshev(integration_order))
        return r

    @staticmethod
    def gaussLobatto(Real rel_tolerance, Real abs_tolerance, Size max_evaluations=10000):
        cdef Integration r = Integration.__new__(Integration)
        r.itg = new AHE.Integration(AHE.Integration.gaussLobatto(rel_tolerance, abs_tolerance, max_evaluations))
        return r


    def __dealloc(self):
        del self.itg


cdef class AnalyticHestonEngine(PricingEngine):

    def __init__(self, HestonModel model, ComplexLogFormula cpx_log=ComplexLogFormula.Gatheral, Integration itg=Integration.gaussLaguerre(128), Real andersen_piterbarg_epsilon=1e-8):

        self._thisptr.reset(
            new AHE(model._thisptr, cpx_log, deref(itg.itg), andersen_piterbarg_epsilon)
        )

```

## Detailed Analysis

### Classes Defined

- `Integration`
- `AnalyticHestonEngine`

### Functions/Methods

- `gaussLaguerre()`
- `gaussLegendre()`
- `gaussChebyshev()`
- `gaussLobatto()`
- `__dealloc()`
- `__init__()`

## Keywords Extracted

10 keywords identified (see `analytic_heston_engine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `HestonModel`
- `Real`
- `cython.operator`
- `dereference`
- `quantlib.models.equity.heston_model`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
