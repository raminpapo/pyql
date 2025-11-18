# Documentation: sabr.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/sabr.pxd`
- **Size:** 1,597 bytes (42 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 1
- Lines of code: 42

## Source Code

```cython
include "../../types.pxi"

cdef extern from 'ql/termstructures/volatility/sabr.hpp' namespace 'QuantLib':
    Real unsafeSabrVolatility(Rate strike,
                              Rate forward,
                              Time expiryTime,
                              Real alpha,
                              Real beta,
                              Real nu,
                              Real rho)

    Real unsafeShiftedSabrVolatility(Rate strike,
                                     Rate forward,
                                     Time expiryTime,
                                     Real alpha,
                                     Real beta,
                                     Real nu,
                                     Real rho,
                                     Real shift)

    Real sabrVolatility(Rate strike,
                        Rate forward,
                        Time expiryTime,
                        Real alpha,
                        Real beta,
                        Real nu,
                        Real rho) except +

    Real shiftedSabrVolatility(Rate strike,
                               Rate forward,
                               Time expriyTime,
                               Real alpha,
                               Real beta,
                               Real nu,
                               Real rho,
                               Real shift) except +

    void validateSabrParameters(Real alpha,
                                Real beta,
                                Real nu,
                                Real rho) except +

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

1 keywords identified (see `sabr.pxd_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
