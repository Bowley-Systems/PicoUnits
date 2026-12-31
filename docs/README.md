### Documentation

The API reference for `PicoUnits` can be found here: [api-reference.pdf](./api-reference.pdf)  

The format specification for `.ut` and `.uiv` can be found here: 
[language.pdf](https://github.com/Bowley-Systems/UnitValues/blob/main/docs/language.pdf)

#### Prefixes

```
Y   =   YOTTA   # 24
Z   =   ZETTA   # 21
E   =   EXA     # 18
P   =   PETA    # 15
T   =   TERA    # 12
G   =   GIGA    # 9
M   =   MEGA    # 6
k   =   KILO    # 3
    =   BASE    # 0
c   =   CENTI   # -2
m   =   MILLI   # -3
u   =   MICRO   # -6
n   =   NANO    # -9
p   =   PICO    # -12
f   =   FEMTO   # -15
a   =   ATTO    # -18
z   =   ZEPTO   # -21
y   =   YOCTO   # -24
```

---

### Contributors

#### Required

- `pylint` as the linter
- `radon` as the complexity analyzer
- `coverage` to check test coverage in (src/tests)
- `tokei` as the code statistics analyzer 
- `CSpell` for spell checking (Code Spell Checker, Bundled Dictionaries)
- `UnitValues` for syntax highlighting for `.ut` and `.uiv`

> *(Note). Ensure that you add words to `picounits`'s `cSpell.json`, not your personal dictionary.*

#### Changelog

The changelog can be found here: [CHANGELOG.md](./CHANGELOG.md)

---

