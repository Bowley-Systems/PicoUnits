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
![Python Version](https://img.shields.io/badge/Python-3.10%2B-006D77?style=flat-square)
![Coverage](https://img.shields.io/badge/coverage-79%25-E14F4C?style=flat-square)
[![PyPI Downloads](https://img.shields.io/pepy/dt/picounits?label=downloads\&style=flat-square\&color=006D77)](https://pepy.tech/projects/picounits)

A dimensional runtime for Python with provenance and a typed DSL.

<!-- Thanks to the guys at python-pendulum for the code-block idea -->

```python
>>> from picounits import *

# Qualities Without Conversion
>>> 100 * MASS
100 (kg)

>>> (100 * MASS).to("lbs")
AttributeError: 'RealPacket' object has no attribute 'to'

# No Prefix Leakage
>>> (1 * MILLI * LENGTH) * (1 * MILLI * LENGTH)
1.0 u(m²)

# Standard Dimensional Analysis
>>> i = 10 * (LENGTH / TIME)
>>> a = 10 * (LENGTH / TIME ** 2)
>>> d = i * (10 * TIME) + 1/2 * a * (10 * TIME) **2
>>> d
600.0 (m)

# Symbolic Operation Tracing
>>> d.info()
Unit: m [m u m]
├── Unit: m [m·s⁻¹ * s]
└── Unit: m [m·s⁻² * s²]
    ├── Unit: m·s⁻² [m·s⁻² * ∅]
    └── Unit: s² [s ^ ∅]
```

### Installation:
```bash
pip install PicoUnits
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
Hence, any semantic notation can be mapped onto the eight fundamental dimensions.

See [`.picounits`](https://github.com/Bowley-Systems/PicoUnits/blob/main/.picounits) for implementation details.

---

### .ut and .uiv

Both formats work together, with `.ut` defining the custom units while `.uiv` encodes qualities using those
definitions.

Within a `.ut` file, a user can encode custom notation as `symbol: construct` pairs:

```
[units]
p: kg*m^-1*s^-2                # Defines the unit for pressure (Pascal)
```

Within a `.uiv` file, a user can encode qualities as `attribute: value prefix(unit)` entries: 

```
[model]
inlet_pressure: 101 k(p)  # 101 kPa using the defined unit p
```

<br>

See [`UnitValues`](https://github.com/Bowley-Systems/UnitValues) for the specification.

### Definitions

<!-- Only is labelled as python as its the closest proxy for .ut syntax highlighting -->

```py
# Filename: units.ut

[version]
format: 0.1.2

T:  kg*s^-2*A^-1
V:  kg*m^2*s^-3*A^-1
```

### Parameters

<!-- Only is labelled as python as its the closest proxy for .uiv syntax highlighting -->

```py
# Filename: params.uiv

[version]
format: 0.1.2

[circuit]
# The current represented as a complex number
current_phasor: 10+1j (A)

voltage_range: [5, 12, 24] k(V)
magnet_grade: [0.836, 1.10] M(A/m), (T)

[coil]
axial_length: 50 m(m)
outer_radius: 17.5 m(m)
inner_radius: 6.25 m(m)
wire_diameter: 1.25 m(m)
fill_factor: 0.7  (∅)
```

### Extraction


```py
>>> from picounits import Parser

>>> p = Parser.open("params.uiv", "units.ut")
>>> p.info()
introduction:.
├── version
│   └── format: 0.1.2
├── circuit
│   ├── current_phasor: 10.000+1.000j (A)
│   ├── voltage_range: [ 5. 12. 24.] k(V)
│   └── magnet_grade: [836.0 k(A_m), 1.1 (T)]
└── coil
    ├── axial_length: 50.000 m(m)
    ├── outer_radius: 17.500 m(m)
    ├── inner_radius: 6.250 m(m)
    ├── wire_diameter: 1.250 m(m)
    └── fill_factor: 0.700 (∅)
```

---

### Documentation

Full documentation is available in the [`docs/`](https://github.com/Bowley-Systems/PicoUnits/tree/main/docs) folder, including changelog, and information for contributors.
