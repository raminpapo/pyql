# Documentation: _blackformula.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/_blackformula.pxd`
- **Size:** 1,098 bytes (28 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 1
- Lines of code: 28

## Source Code

```cython
include '../types.pxi'
from quantlib.option cimport OptionType

cdef extern from 'ql/pricingengines/blackformula.hpp' namespace 'QuantLib':

    Real blackFormula(OptionType optionType,
                      Real strike,
                      Real forward,
                      Real stdDev,
                      Real discount,
                      Real displacement) except +

    Real blackFormulaImpliedStdDev(OptionType optionType,
                                   Real strike,
                                   Real forward,
                                   Real blackPrice,
                                   Real discount,
                                   Real displacement,
                                   Real guess,
                                   Real accuracy,
                                   Natural maxIterations) except +

    Real bachelierBlackFormula(OptionType optionType,
                               Real strike,
                               Real forward,
                               Real stdDev,
                               Real discount) except +

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

1 keywords identified (see `_blackformula.pxd_kw.md`)

## Related Files

**Imported modules:**

- `OptionType`
- `quantlib.option`

---
*Generated: 2025-11-18 08:04:21*
