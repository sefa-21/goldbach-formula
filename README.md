# Pmin and Qmax Formulas for Goldbach Prime Pairs

For every even number 2n ≥ 6, these formulas give the first prime pair (p, 2n − p), the one with the smallest p, as a single sum–product expression.

**Indicator function**

```
C(n, p) = 1   if both p and 2n − p are prime
C(n, p) = 0   otherwise
```

**Smaller prime**

```
Pmin(2n) = Σ_{p=3}^{n} p · C(n,p) · Π_{j=3}^{p-1} (1 − C(n,j))
```

**Larger prime**

```
Qmax(2n) = Σ_{p=3}^{n} (2n − p) · C(n,p) · Π_{j=3}^{p-1} (1 − C(n,j))
```

The product term is 1 until the first valid pair is found and 0 afterwards, so only the first pair contributes to the sum. Therefore `Pmin(2n) + Qmax(2n) = 2n`. If 2n has no prime pair, the formula returns 0.

**Examples:** 10 = 3 + 7, 36 = 5 + 31, 1,000,000 = 17 + 999,983.

## Files

| File | Description |
|---|---|
| `Goldbach_Pmin_Qmax_Formulas_EN.pdf` | Paper (English): formulas, examples, table of values, code, handwritten notes |
| `Goldbach_Pmin_Qmax_Formulleri_TR.pdf` | Same paper in Turkish |
| `goldbach_formul.py` | Python implementation of Pmin and Qmax |
| `goldbach_arayuz.py` | Simple graphical interface (tkinter) |

## Usage

Python 3.10 or later.

```
python goldbach_formul.py     # command line
python goldbach_arayuz.py     # graphical interface
```

```python
from goldbach_formul import Pmin, Qmax
Pmin(36), Qmax(36)   # (5, 31)
```

The code uses Turkish identifiers (`asal` = prime, `cift` = even number, `ikili` = pair, `elek` = sieve).
