# Documentation: Makefile

## File Metadata

- **Path:** `Makefile`
- **Size:** 891 bytes (40 lines)
- **Language:** text
- **Extension:** ``

## Overview

This is a text source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 40

## Source Code

```text
build:
	python setup.py build_ext --inplace -j 8

build2:
	python2 setup.py build_ext --inplace -j 8

docs:
	make -C docs html

install:
	pip install .

uninstall:
	pip uninstall quantlib

tests-preload:
	LD_PRELOAD=/opt/QuantLib-1.1/lib/libQuantLib.so nosetests -v quantlib/test

tests: build
	python -m unittest discover -v

tests2: build2
	python2 -m unittest discover -v

build_ex:
	g++ -m32 -I/opt/local/include/ -I/opt/local/include/boost quantlib_test2.cpp \
    -o test2 -L/opt/local/lib/ -lQuantLib

clean:
	find quantlib -name \*.so -exec rm {} +
	find quantlib -name \*.pyc -exec rm {} +
	find quantlib -name \*.cpp -exec rm {} +
	find quantlib -name \*.c -exec rm {} +
	find quantlib -name \*.h -exec rm {} +
	-rm quantlib/termstructures/yields/{piecewise_yield_curve,discount_curve,forward_curve,zero_curve}.{pxd,pyx}
	rm -rf build
	rm -rf dist

.PHONY: build build2 docs clean

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `Makefile_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
