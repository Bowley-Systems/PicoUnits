<!--
#006d77ff -> deep, muted teal-green 
#d92c2aff -> bold, warm crimson-red 

Thanks for downloading our PicoUnits repository `▽`ʃ♡
- William Bowley (2027/01/01)
-->

<p align="center">
  <img 
    src="https://raw.githubusercontent.com/Bowley-Systems/PicoUnits/refs/heads/main/media/logo.png" 
    alt="PicoUnits" 
    width="700"
  >
</p>

<br>

![Version](https://img.shields.io/badge/Version-1.1.4-006D77?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-E14F4C?style=flat-square)
![Python  Version](https://img.shields.io/badge/Python-3.10%2B-006D77?style=flat-square)
![Coverage](https://img.shields.io/badge/coverage-80%25-E14F4C?style=flat-square)
[![PyPI Downloads](https://img.shields.io/pepy/dt/picounits?label=downloads\&style=flat-square\&color=006D77)](https://pepy.tech/projects/picounits)

A dimensional runtime for Python with provenance and a typed DSL.

<!-- Thanks to the dudes at python-pendulum for the code-block idea -->

```python
>>> from picounits import *

# Qualities Without Conversion
>>> 100 * MASS
100 (kg)

>>> (100 * MASS).to("lbs")
$

$ python
>>> Python 3.13.5 [MSC v.1943 64 bit (AMD64)] on win32
# Uh, Anyways

# No Prefix Leakage
>>> (1 * MILLI * LENGTH) * (1 * MILLI * LENGTH)
1.0 u(m²)

# Standard Dimensional Analysis
>>> initial = 10 * (LENGTH / TIME)
>>> acceleration = 10 * (LENGTH / TIME ** 2)
>>> distance = initial * (10 * TIME) + 1/2 * acceleration * (10 * TIME) **2
>>> distance
600.0 (m)

# Symbolic Operation Tracing
>>> distance.info()
Unit: m [m u m]
├── Unit: m [m·s⁻¹ * s]
└── Unit: m [m·s⁻² * s²]
    ├── Unit: m·s⁻² [m·s⁻² * ∅]
    └── Unit: s² [s ^ ∅]
```

---

### Unit Frames

A unit frame defines the dimensional system used by an application.

For example:
 
```text
[symbols]
time: s
length: m
mass: kg
current: A
temperature: K
amount: mol
luminosity: cd
dimensionless: ∅
```

The dimensional environment is independent of the notation used to represent it. <br>
Hence, any semantic representation can be used. 

However, PicoUnits operates on a fixed set of fundamental dimensions and prefixes. <br>

See [`.picounits`](https://github.com/Bowley-Systems/PicoUnits/blob/main/.picounits) for implementation details.

---

### .ut and .uiv

Both are dimensionally aware formats: `.ut` defines custom units, while `.uiv` encodes quantities as:

```
attribute: value prefix(unit)
```

<br>

`.ut` defines the custom units for your unit system:
```
[units]
p: kg*m^-1*s^-2                # Defines the unit for pressure (Pascal)
```

`.uiv` defines the quantities within your unit system:

```
[model]
inlet_pressure: 101 k(p)  # 101 kPa using the defined unit p
```

### Usage

```
[version]
format: 0.1.2

[circuit]
# The current represented as a complex number
current_phasor: 10+1j (A)

current_range: [0, 3] (A)
voltage_range: [5, 12, 24] k(kg*m^2*s^-3*A^-1)      # Voltage
magnet_grade: [0.836, 1.10] M(A/m), (kg*s^-2*A^-1)  # H, B fields

[coil]
axial_length: 50 m(m)
outer_radius: 17.5 m(m)
inner_radius: 6.25 m(m)
wire_diameter: 1.25 m(m)
fill_factor: 0.7  (∅)
```

<br>

```py
>>> from picounits import Parser

>>> parameters = Parser.open("introduction.uiv", "introduction.ut")
>>> parameters.info()
introduction:.
├── version
│   └── format: 0.1.2
├── circuit
│   ├── current_phasor: 10.000+1.000j (A)
│   ├── current_range: [0. 3.] (A)
│   ├── voltage_range: [ 5. 12. 24.] k(V)
│   └── magnet_grade: [836.0 k(A_m), 1.1 (T)]
└── coil
    ├── axial_length: 50.000 m(m)
    ├── outer_radius: 17.500 m(m)
    ├── inner_radius: 6.250 m(m)
    ├── wire_diameter: 1.250 m(m)
    └── fill_factor: 0.700 (∅)
```

<br>

See [`UnitValues`](https://github.com/Bowley-Systems/UnitValues) for language specification.

---

### Installation 
 
To install:

```bash
pip install PicoUnits
```

#### Documentation

Full documentation is available in the [`docs/`](https://github.com/Bowley-Systems/PicoUnits/tree/main/docs) folder including changelog, and information for contributors.

---
