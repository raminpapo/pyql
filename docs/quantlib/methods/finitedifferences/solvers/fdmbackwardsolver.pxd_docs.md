# Documentation: fdmbackwardsolver.pxd

## File Metadata

- **Path:** `quantlib/methods/finitedifferences/solvers/fdmbackwardsolver.pxd`
- **Size:** 510 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 17

## Source Code

```cython
cimport quantlib.methods.finitedifferences.solvers._fdmbackwardsolver as _fdm

cdef extern from 'ql/methods/finitedifferences/solvers/fdmbackwardsolver.hpp' namespace 'QuantLib::FdmSchemeDesc':
    cpdef enum FdmSchemeType:
        HundsdorferType
        DouglasType
        CraigSneydType
        ModifiedCraigSneydType
        ImplicitEulerType
        ExplicitEulerType
        MethodOfLinesType
        TrBDF2Type
        CrankNicolsonType

cdef class FdmSchemeDesc:
    cdef _fdm.FdmSchemeDesc* _thisptr

```

## Detailed Analysis

### Classes Defined

- `FdmSchemeDesc`

## Keywords Extracted

5 keywords identified (see `fdmbackwardsolver.pxd_kw.md`)

## Related Files

**Imported modules:**

- `quantlib.methods.finitedifferences.solvers._fdmbackwardsolver`

---
*Generated: 2025-11-18 08:04:21*
