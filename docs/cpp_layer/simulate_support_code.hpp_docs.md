# Documentation: simulate_support_code.hpp

## File Metadata

- **Path:** `cpp_layer/simulate_support_code.hpp`
- **Size:** 386 bytes (19 lines)
- **Language:** cpp
- **Extension:** `.hpp`

## Overview



**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 19

## Source Code

```cpp
#include <ql/stochasticprocess.hpp>
#include <ql/timegrid.hpp>
#include <ql/shared_ptr.hpp>

using namespace QuantLib;

namespace PyQL {

  /*
   * Multipath simulator
   */

    void simulateMP(const ext::shared_ptr<QuantLib::StochasticProcess>& process,
                    int nbPaths, TimeGrid& grid, BigNatural seed,
                    bool antithetic_variates, double *res);


}

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `simulate_support_code.hpp_kw.md`)

## Related Files


**Included files:**

- `ql/shared_ptr.hpp`
- `ql/stochasticprocess.hpp`
- `ql/timegrid.hpp`

---
*Generated: 2025-11-18 08:04:21*
