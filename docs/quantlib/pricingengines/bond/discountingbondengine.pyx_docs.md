# Documentation: discountingbondengine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/bond/discountingbondengine.pyx`
- **Size:** 653 bytes (21 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""
 Copyright (C) 2011, Enthought Inc

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 21

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""
from . cimport _discountingbondengine as _dbe

from ..engine cimport PricingEngine

from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure

cdef class DiscountingBondEngine(PricingEngine):

    def __init__(self, HandleYieldTermStructure discount_curve):
        """
        """

        self._thisptr.reset(new _dbe.DiscountingBondEngine(discount_curve.handle))

```

## Detailed Analysis

### Classes Defined

- `DiscountingBondEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

11 keywords identified (see `discountingbondengine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..engine`
- `HandleYieldTermStructure`
- `PricingEngine`
- `_discountingbondengine`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
