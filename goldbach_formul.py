"""
2n >= 6 çift sayıları için asal ikili formülleri (defterdeki formül).

C(n, p) = 1  -> hem p hem de 2n - p asal ise (geçerli asal ikili var)
C(n, p) = 0  -> ikiliden biri bile asal değilse

Pmin(2n) = Σ_{p=3}^{n} p        · C(n,p) · Π_{j=3}^{p-1} (1 - C(n,j))   (küçük asal)
Qmax(2n) = Σ_{p=3}^{n} (2n - p) · C(n,p) · Π_{j=3}^{p-1} (1 - C(n,j))   (büyük asal)

Çarpım terimi, p'den önce geçerli bir ikili bulunduysa terimi 0 yapar;
böylece sadece ilk (en küçük p'li) asal ikili toplama girer.

Hız için:
- Asallık, bir kez kurulan Eratosthenes eleğinden okunur.
- Π (1 - C(n,j)) her p için baştan hesaplanmaz, toplam boyunca güncellenir.
- Çarpım 0 olduktan sonra kalan tüm terimler 0 olduğundan döngü orada biter.
"""

_elek = bytearray()


def _elek_hazirla(limit: int) -> None:
    """0..limit arası sayılar için asallık tablosu (1 = asal)."""
    global _elek
    if len(_elek) > limit:
        return
    limit = max(limit, 2 * len(_elek), 1000)
    e = bytearray([1]) * (limit + 1)
    e[0] = e[1] = 0
    i = 2
    while i * i <= limit:
        if e[i]:
            e[i * i::i] = bytes(len(range(i * i, limit + 1, i)))
        i += 1
    _elek = e


def asal_mi(k: int) -> bool:
    if k < 0:
        return False
    _elek_hazirla(k)
    return bool(_elek[k])


def C(n: int, p: int) -> int:
    """p ve 2n-p ikisi de asalsa 1, değilse 0."""
    _elek_hazirla(2 * n)
    return 1 if _elek[p] and _elek[2 * n - p] else 0


def _kontrol(cift: int) -> int:
    if cift < 6 or cift % 2:
        raise ValueError("2n >= 6 olan bir çift sayı girin")
    _elek_hazirla(cift)
    return cift // 2


def _formul(cift: int, terim) -> int:
    n = _kontrol(cift)
    toplam = 0
    carpim = 1                      # Π_{j=3}^{p-1} (1 - C(n, j))
    for p in range(3, n + 1):
        c = C(n, p)
        toplam += terim(p) * c * carpim
        carpim *= (1 - c)
        if carpim == 0:             # sonraki tüm terimler 0
            break
    return toplam


def Pmin(cift: int) -> int:
    """2n = cift için küçük asal."""
    return _formul(cift, lambda p: p)


def Qmax(cift: int) -> int:
    """2n = cift için büyük asal."""
    return _formul(cift, lambda p: cift - p)


def tum_ikililer(cift: int, sinir: int | None = None):
    """(p, 2n-p) asal ikilileri; sinir verilirse en fazla o kadarı."""
    n = _kontrol(cift)
    sonuc = []
    for p in range(3, n + 1):
        if C(n, p):
            sonuc.append((p, cift - p))
            if sinir and len(sonuc) >= sinir:
                break
    return sonuc


def ikili_sayisi(cift: int) -> int:
    n = _kontrol(cift)
    return sum(1 for p in range(3, n + 1) if _elek[p] and _elek[cift - p])


if __name__ == "__main__":
    # Defterdeki örnekler
    assert Pmin(10) == 3 and Qmax(10) == 7
    assert Qmax(36) == 31

    sayi = int(input("2n >= 6 çift sayı girin: "))
    print(f"Pmin({sayi}) = {Pmin(sayi)}")
    print(f"Qmax({sayi}) = {Qmax(sayi)}")
    print(f"{sayi} = {Pmin(sayi)} + {Qmax(sayi)}")
