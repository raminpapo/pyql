# Documentation: sabr.pyx

## File Metadata

- **Path:** `quantlib/termstructures/volatility/sabr.pyx`
- **Size:** 1,902 bytes (48 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 5
- Lines of code: 48

## Source Code

```cython
def unsafe_sabr_volatility(Rate strike,
                           Rate forward,
                           Time expiryTime,
                           Real alpha,
                           Real beta,
                           Real nu,
                           Real rho):
    return unsafeSabrVolatility(strike, forward, expiryTime,
                                alpha, beta, nu, rho)

def unsafe_shifted_sabr_volatility(Rate strike,
                                   Rate forward,
                                   Time expiryTime,
                                   Real alpha,
                                   Real beta,
                                   Real nu,
                                   Real rho,
                                   Real shift):
    return unsafeShiftedSabrVolatility(strike, forward, expiryTime,
                                       alpha, beta, nu, rho, shift)

def sabr_volatility(Rate strike,
                    Rate forward,
                    Time expiryTime,
                    Real alpha,
                    Real beta,
                    Real nu,
                    Real rho):
    return sabrVolatility(strike, forward, expiryTime,
                          alpha, beta, nu, rho)

def shifted_sabr_volatility(Rate strike,
                            Rate forward,
                            Time expriyTime,
                            Real alpha,
                            Real beta,
                            Real nu,
                            Real rho,
                            Real shift):
    return shiftedSabrVolatility(strike, forward, expriyTime,
                                 alpha, beta, nu, rho, shift)

def validate_sabr_parameters(Real alpha,
                             Real beta,
                             Real nu,
                             Real rho):
    return validateSabrParameters(alpha, beta, nu, rho)

```

## Detailed Analysis


### Functions/Methods

- `unsafe_sabr_volatility()`
- `unsafe_shifted_sabr_volatility()`
- `sabr_volatility()`
- `shifted_sabr_volatility()`
- `validate_sabr_parameters()`

## Keywords Extracted

5 keywords identified (see `sabr.pyx_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
