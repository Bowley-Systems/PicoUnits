<!--
#006d77ff -> deep, muted teal-green 
#d92c2aff -> bold, warm crimson-red 

Thanks for downloading our PicoUnits repository `▽`ʃ♡
- William Bowley (2026/11/01)
-->

<p align="center">
  <img 
    src="https://raw.githubusercontent.com/Bowley-Systems/PicoUnits/refs/heads/main/media/logo.png" 
    alt="Logo" 
    width="700"
  >
</p>

<br>

![Version](https://img.shields.io/badge/Version-1.1.4-006D77?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-E14F4C?style=flat-square)
![Python  Version](https://img.shields.io/badge/Python-3.10%2B-006D77?style=flat-square)
![Coverage](https://img.shields.io/badge/coverage-80%25-E14F4C?style=flat-square)
[![PyPI Downloads](https://img.shields.io/pepy/dt/picounits?label=downloads\&style=flat-square\&color=006D77)](https://pepy.tech/projects/picounits)

A dimensional runtime for Python with provenance, <br> 
and a `.uiv` DSL whose files import as typed quantities.

<!-- Thanks to the dudes at python-pendulum for the code-block idea -->

```python
>>> from picounits import *

>>> 100 * MASS
100.0 (kg)

# Standard Dimensional Analysis
>>> initial = 10 * (LENGTH / TIME)
>>> acceleration = 10 * (LENGTH / TIME ** 2)
>>> distance = initial * (10 * TIME) + 1/2 * acceleration * (10 * TIME) **2
>>> distance
600.0 (m)

# Symbolic Operation Tracing
>>> distance.info()
Unit: m [m U m]
├── Unit: m [m·s⁻¹ * s]
└── Unit: m [m·s⁻² * s²]
    ├── Unit: m·s⁻² [m·s⁻² * ∅]
    └── Unit: s² [s ^ ∅]
```

### Installation 
 
To install:

```bash
pip install PicoUnits
```

#### Documentation

Full documentation is available in the [`docs/`](https://github.com/Bowley-Systems/PicoUnits/tree/main/docs) folder including API reference, changelog, and contributors.

---
