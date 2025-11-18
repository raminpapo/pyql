# Documentation: constraint_support_code.cpp

## File Metadata

- **Path:** `cpp_layer/constraint_support_code.cpp`
- **Size:** 1,342 bytes (48 lines)
- **Language:** cpp
- **Extension:** `.cpp`

## Overview



**Code Statistics:**
- Classes: 2
- Functions/Methods: 1
- Lines of code: 48

## Source Code

```cpp

/*
 * The HestonHullWhiteCorrelationConstraint is defined in the test suite
 *
 * code copied from test-suite/hybridhestonhullwhiteprocess.cpp
 */

#include <ql/types.hpp>
#include <ql/math/optimization/constraint.hpp>
#include <ql/math/functional.hpp>

namespace QuantLib {

   class HestonHullWhiteCorrelationConstraint : public Constraint {
      private:
        class Impl : public Constraint::Impl {
          public:
            Impl(Real equityShortRateCorr)
            : equityShortRateCorr_(equityShortRateCorr) {}

            bool test(const Array& params) const {
                const Real rho = params[3];

                return (  squared(rho)
                        + squared(equityShortRateCorr_) <= 1.0);
            }
          private:
            const Real equityShortRateCorr_;
        };
      public:
        HestonHullWhiteCorrelationConstraint() {}
        HestonHullWhiteCorrelationConstraint(Real equityShortRateCorr)
        : Constraint(ext::shared_ptr<Constraint::Impl>(
             new HestonHullWhiteCorrelationConstraint::Impl(
                 equityShortRateCorr))) {}
   };


    typedef ext::shared_ptr<Constraint> CT;

    CT constraint_factory(Real equityShortRateCorr) {

        CT ct = ext::make_shared<HestonHullWhiteCorrelationConstraint>(equityShortRateCorr);

        return ct;
    };
}

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

4 keywords identified (see `constraint_support_code.cpp_kw.md`)

## Related Files

**Imported modules:**

- `test`

**Included files:**

- `ql/math/functional.hpp`
- `ql/math/optimization/constraint.hpp`
- `ql/types.hpp`

---
*Generated: 2025-11-18 08:04:21*
