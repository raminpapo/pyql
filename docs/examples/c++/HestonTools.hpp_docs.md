# Documentation: HestonTools.hpp

## File Metadata

- **Path:** `examples/c++/HestonTools.hpp`
- **Size:** 697 bytes (19 lines)
- **Language:** cpp
- **Extension:** `.hpp`

## Overview

evaluate fitting error on benchmark with parameter set

**Code Statistics:**
- Classes: 0
- Functions/Methods: 1
- Lines of code: 19

## Source Code

```cpp
#ifndef HESTONTOOLS_HPP_INCLUDED
#define HESTONTOOLS_HPP_INCLUDED

#include <ql/quantlib.hpp>
#include "CsvHelper.hpp"

using namespace QuantLib;

// evaluate fitting error on benchmark with parameter set
Real HestonPriceBenchmark(Handle<Quote> &s0, std::vector<CALIB> &c, std::vector<RD> &rd,
                          std::vector<double> p, double sdCutOff);

std::vector<double> HestonCalibration(Handle<Quote> &s0, std::vector<CALIB> &c, std::vector<RD> &rd);

void HestonSimulate(std::vector<vector<double> >& res, Handle<Quote> &s0, std::vector<RD> &rd,
                    std::vector<double> p, int nbPaths, int nbSteps, Time horizon, BigNatural seed);

#endif // HESTONTOOLS_HPP_INCLUDED

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `HestonTools.hpp_kw.md`)

## Related Files


**Included files:**

- `CsvHelper.hpp`
- `ql/quantlib.hpp`

---
*Generated: 2025-11-18 08:04:22*
