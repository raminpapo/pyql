# Documentation: simulate_support_code.cpp

## File Metadata

- **Path:** `cpp_layer/simulate_support_code.cpp`
- **Size:** 1,463 bytes (42 lines)
- **Language:** cpp
- **Extension:** `.cpp`

## Overview



**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 42

## Source Code

```cpp
#include <ql/math/randomnumbers/rngtraits.hpp>
#include <ql/methods/montecarlo/multipathgenerator.hpp>
#include <ql/stochasticprocess.hpp>
#include <ql/methods/montecarlo/path.hpp>
#include <algorithm>

/*
 * Multipath simulator. A multipath simulator is needed when the stochastic
 * process involves more than 1 brownian. For example, Heston's model involves
 * the simulation of the variance process and the simulation of the price process
 */

using namespace QuantLib;

namespace PyQL {

    void simulateMP(const ext::shared_ptr<StochasticProcess>& process,
                    int nbPaths, TimeGrid& grid, BigNatural seed,
                    bool antithetic_variates, double *res) {

        typedef PseudoRandom::rsg_type rsg_type;
        typedef MultiPathGenerator<rsg_type>::sample_type sample_type;
        Size assets = process->factors();
        rsg_type rsg = PseudoRandom::make_sequence_generator(
            (grid.size() - 1) * assets, seed);

        MultiPathGenerator<rsg_type> generator(process, grid, rsg, false);

        // fill simulated paths
        for (int i=0; i<nbPaths; ++i) {
            const bool antithetic = (i%2)==0 ? false : true;

            sample_type sample = antithetic_variates ?
                (antithetic ? generator.antithetic(): generator.next()) :
                generator.next();

            Path p1 = sample.value[0];
            std::copy(p1.begin(), p1.end(), res + i * grid.size());
        }
    }
}

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

4 keywords identified (see `simulate_support_code.cpp_kw.md`)

## Related Files


**Included files:**

- `algorithm`
- `ql/math/randomnumbers/rngtraits.hpp`
- `ql/methods/montecarlo/multipathgenerator.hpp`
- `ql/methods/montecarlo/path.hpp`
- `ql/stochasticprocess.hpp`

---
*Generated: 2025-11-18 08:04:21*
