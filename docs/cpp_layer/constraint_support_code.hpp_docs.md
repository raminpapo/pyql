# Documentation: constraint_support_code.hpp

## File Metadata

- **Path:** `cpp_layer/constraint_support_code.hpp`
- **Size:** 646 bytes (25 lines)
- **Language:** cpp
- **Extension:** `.hpp`

## Overview



**Code Statistics:**
- Classes: 1
- Functions/Methods: 0
- Lines of code: 25

## Source Code

```cpp

/*
 * The HestonHullWhiteCorrelationConstraint is defined in the test suite
 * but is needed to calibrate hybrid Heston-HW models
 *
 * code copied from test-suite/hybridhestonhullwhiteprocess.cpp
 */

#include <ql/types.hpp>
#include <ql/math/optimization/constraint.hpp>
#include <ql/shared_ptr.hpp>

namespace QuantLib {

   class HestonHullWhiteCorrelationConstraint : public Constraint {
      public:
        HestonHullWhiteCorrelationConstraint();
        HestonHullWhiteCorrelationConstraint(double equityShortRateCorr);
    };

    // wrapper function 
    ext::shared_ptr<Constraint> constraint_factory(double equityShortRateCorr);
}


```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `constraint_support_code.hpp_kw.md`)

## Related Files

**Imported modules:**

- `test`

**Included files:**

- `ql/math/optimization/constraint.hpp`
- `ql/shared_ptr.hpp`
- `ql/types.hpp`

---
*Generated: 2025-11-18 08:04:21*
