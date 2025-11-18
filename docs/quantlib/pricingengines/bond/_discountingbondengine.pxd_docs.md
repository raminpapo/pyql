# Documentation: _discountingbondengine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/bond/_discountingbondengine.pxd`
- **Size:** 845 bytes (22 lines)
- **Language:** cython
- **Extension:** `.pxd`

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
- Lines of code: 22

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from libcpp cimport bool

from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.handle cimport Handle, optional
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure

cdef extern from 'ql/pricingengines/bond/discountingbondengine.hpp' namespace \
    'QuantLib' nogil:

    cdef cppclass DiscountingBondEngine(PricingEngine):
        DiscountingBondEngine(Handle[YieldTermStructure]& discountCurve)
        DiscountingBondEngine(Handle[YieldTermStructure]& discountCurve,
                optional[bool] includeSettlementDateFlows)

```

## Detailed Analysis

### Classes Defined

- `DiscountingBondEngine`

## Keywords Extracted

11 keywords identified (see `_discountingbondengine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `PricingEngine`
- `YieldTermStructure`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.termstructures._yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
