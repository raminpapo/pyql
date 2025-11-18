# Documentation: fdmbackwardsolver.pyx

## File Metadata

- **Path:** `quantlib/methods/finitedifferences/solvers/fdmbackwardsolver.pyx`
- **Size:** 2,622 bytes (87 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 26
- Lines of code: 87

## Source Code

```cython
cimport cython
from quantlib.types cimport Real

from quantlib.handle cimport shared_ptr
cimport quantlib.methods.finitedifferences.solvers._fdmbackwardsolver as _fdm

cdef class FdmLinearOpComposite:
    pass

cdef class FdmStepConditionComposite:
    pass

@cython.final
cdef class FdmSchemeDesc:

    def __dealloc__(self):
        del self._thisptr

    def __init__(self, FdmSchemeType type, Real theta, Real mu):
        self._thisptr = new _fdm.FdmSchemeDesc(type, theta, mu)

    @property
    def type(self):
        return FdmSchemeType(self._thisptr.type)

    @property
    def theta(self):
        return self._thisptr.theta

    @property
    def mu(self):
        return self._thisptr.mu

    @staticmethod
    def Douglas():
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.Douglas())
        return r

    @staticmethod
    def CrankNicolson():
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.CrankNicolson())
        return r

    @staticmethod
    def ImplicitEuler():
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.ImplicitEuler())
        return r

    @staticmethod
    def ExplicitEuler():
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.ExplicitEuler())
        return r

    @staticmethod
    def CraigSneyd():
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.CraigSneyd())
        return r

    @staticmethod
    def ModifiedCraigSneyd():
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.Hundsdorfer())
        return r

    @staticmethod
    def Hundsdorfer():
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.ModifiedHundsdorfer())
        return r

    @staticmethod
    def MethodOfLines(Real eps=0.001, Real relInitStepSize=0.01):
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.MethodOfLines(eps, relInitStepSize))
        return r

    @classmethod
    def TrBDF2(cls):
        cdef FdmSchemeDesc r = FdmSchemeDesc.__new__(FdmSchemeDesc)
        r._thisptr = new _fdm.FdmSchemeDesc(_fdm.FdmSchemeDesc.TrBDF2())
        return r

```

## Detailed Analysis

### Classes Defined

- `FdmLinearOpComposite`
- `FdmStepConditionComposite`
- `FdmSchemeDesc`

### Functions/Methods

- `__dealloc__()`
- `__init__()`
- `type()`
- `theta()`
- `mu()`
- `Douglas()`
- `CrankNicolson()`
- `ImplicitEuler()`
- `ExplicitEuler()`
- `CraigSneyd()`
- `ModifiedCraigSneyd()`
- `Hundsdorfer()`
- `MethodOfLines()`
- `TrBDF2()`

## Keywords Extracted

18 keywords identified (see `fdmbackwardsolver.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `cython`
- `quantlib.handle`
- `quantlib.methods.finitedifferences.solvers._fdmbackwardsolver`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
