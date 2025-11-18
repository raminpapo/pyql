# Documentation: _fdmbackwardsolver.pxd

## File Metadata

- **Path:** `quantlib/methods/finitedifferences/solvers/_fdmbackwardsolver.pxd`
- **Size:** 1,113 bytes (37 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 37

## Source Code

```cython
from quantlib.types cimport Real

cdef extern from 'ql/methods/finitedifferences/solvers/fdmbackwardsolver.hpp' namespace 'QuantLib':
   cdef cppclass FdmSchemeDesc:
       enum FdmSchemeType:
           pass

       FdmSchemeDesc(FdmSchemeDesc&) # default copy constructor
       FdmSchemeDesc(FdmSchemeType type, Real theta, Real mu);

       const FdmSchemeType type
       const Real theta
       const Real mu

       #some default schema descriptions
       @staticmethod
       FdmSchemeDesc Douglas() # same as Crank-Nicolson in 1 dimension
       @staticmethod
       FdmSchemeDesc CrankNicolson()
       @staticmethod
       FdmSchemeDesc ImplicitEuler()
       @staticmethod
       FdmSchemeDesc ExplicitEuler()
       @staticmethod
       FdmSchemeDesc CraigSneyd()
       @staticmethod
       FdmSchemeDesc ModifiedCraigSneyd()
       @staticmethod
       FdmSchemeDesc Hundsdorfer()
       @staticmethod
       FdmSchemeDesc ModifiedHundsdorfer()
       @staticmethod
       FdmSchemeDesc MethodOfLines(
            Real eps, Real relInitStepSize)
       @staticmethod
       FdmSchemeDesc TrBDF2()

```

## Detailed Analysis

### Classes Defined

- `FdmSchemeDesc`

## Keywords Extracted

3 keywords identified (see `_fdmbackwardsolver.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Real`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
