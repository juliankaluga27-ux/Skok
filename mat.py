"""Kurs matematyki (beta): zadania i odpowiedzi liczy skrypt, więc wyniki są zawsze poprawne.

Zadanie to [polecenie, odpowiedź, zła1, zła2, 'wybor'] albo [polecenie, odpowiedź, '', '', 'wpisz'].
"""
import random
from fractions import Fraction

R = random.Random(35)
TYPES = ['wybor', 'wpisz', 'wybor', 'wpisz', 'wybor', 'wpisz']


def num(x):
    """Liczba po polsku: przecinek dziesiętny, bez zbędnych zer."""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    s = ('%.2f' % float(x)).rstrip('0').rstrip('.')
    assert Fraction(s) == x, x
    return s.replace('.', ',')


def wrong(ans, *extra):
    """Dwie wiarygodne, różne od siebie złe odpowiedzi."""
    ans = Fraction(ans)
    pool = [Fraction(e) for e in extra if e is not None and Fraction(e) != ans and Fraction(e) >= 0]
    step = Fraction(1, 10) if ans.denominator > 1 else 1
    for d in (1, 10, 2, -1, -10, -2, 5, -5):
        pool.append(ans + d * step)
    out = []
    for p in pool:
        if p >= 0 and p != ans and p not in out:
            out.append(p)
        if len(out) == 2:
            break
    return [num(p) for p in out]


def task(kind, q, ans, *extra):
    if kind == 'wpisz':
        return [q, num(ans), '', '', 'wpisz']
    return [q] + [num(ans)] + wrong(ans, *extra) + ['wybor']


def lesson(title, theory, make, n=6):
    qs, seen = [], set()
    while len(qs) < n:
        kind = TYPES[len(qs) % len(TYPES)]
        q = make(kind)
        key = (q[0], q[1])
        if key in seen:
            continue
        seen.add(key)
        qs.append(q)
    return [title, theory, qs]


def text_task(q, ans, w1, w2):
    assert len({ans, w1, w2}) == 3
    return [q, ans, w1, w2, 'wybor']


# 1. Dodawanie i odejmowanie
def add20(k):
    a, b = R.randint(3, 9), R.randint(3, 9)
    while a + b <= 10:
        a, b = R.randint(3, 9), R.randint(3, 9)
    return task(k, '%d + %d = ?' % (a, b), a + b, a + b - 10)


def sub20(k):
    s = R.randint(11, 18)
    b = R.randint(s - 9, 9)
    return task(k, '%d − %d = ?' % (s, b), s - b, s - b + 10)


def add100(k):
    a, b = R.randint(15, 68), R.randint(12, 31)
    while (a % 10) + (b % 10) < 10 or a + b > 100:
        a, b = R.randint(15, 68), R.randint(12, 31)
    return task(k, '%d + %d = ?' % (a, b), a + b, a + b - 10)


def sub100(k):
    a, b = R.randint(41, 95), R.randint(12, 38)
    while (a % 10) >= (b % 10):
        a, b = R.randint(41, 95), R.randint(12, 38)
    return task(k, '%d − %d = ?' % (a, b), a - b, a - b + 10)


# 2. Mnożenie i dzielenie
def mul5(k):
    a, b = R.randint(2, 5), R.randint(2, 5)
    return task(k, '%d × %d = ?' % (a, b), a * b, a + b)


def mul10(k):
    a, b = R.randint(6, 9), R.randint(3, 9)
    return task(k, '%d × %d = ?' % (a, b), a * b, a * (b - 1), (a - 1) * b)


def div(k):
    a, b = R.randint(3, 9), R.randint(3, 9)
    return task(k, '%d : %d = ?' % (a * b, b), a, a + 1, b)


def tens(k):
    a = R.randint(3, 48)
    form = R.randint(0, 2)
    if form == 0:
        return task(k, '%d × 10 = ?' % a, a * 10, a * 100)
    if form == 1:
        return task(k, '%d × 100 = ?' % a, a * 100, a * 10)
    return task(k, '%d : 10 = ?' % (a * 10), a, a * 100)


# 3. Kolejność działań
def mul_first(k):
    a, b, c = R.randint(2, 20), R.randint(2, 9), R.randint(2, 9)
    return task(k, '%d + %d × %d = ?' % (a, b, c), a + b * c, (a + b) * c)


def brackets(k):
    a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(2, 6)
    return task(k, '(%d + %d) × %d = ?' % (a, b, c), (a + b) * c, a + b * c)


def left_right(k):
    b, c = R.randint(2, 9), R.randint(2, 9)
    a = R.randint(b + c + 1, 30)
    return task(k, '%d − %d + %d = ?' % (a, b, c), a - b + c, a - b - c)


def squares(k):
    n = R.randint(2, 12)
    return task(k, '%d² = ?' % n, n * n, 2 * n, n * n + n)


# 4. Ułamki
def part(k):
    d = R.choice([2, 3, 4, 5])
    n = d * R.randint(2, 10)
    return task(k, '1/%d z %d = ?' % (d, n), n // d, n * d, n - n // d)


def frac_of(k):
    d = R.choice([3, 4, 5])
    a = R.randint(2, d - 1)
    n = d * R.randint(2, 8)
    return task(k, '%d/%d z %d = ?' % (a, d, n), n // d * a, n // d, n // a if n % a == 0 else n // d + a)


def compare(k):
    if R.random() < .5:
        d = R.choice([5, 6, 7, 8, 9])
        nums = R.sample(range(1, d), 3)
        fr = ['%d/%d' % (x, d) for x in nums]
        best = '%d/%d' % (max(nums), d)
    else:
        n = R.randint(1, 2)
        dens = R.sample(range(n + 1, 10), 3)
        fr = ['%d/%d' % (n, x) for x in dens]
        best = '%d/%d' % (n, min(dens))
    others = [f for f in fr if f != best]
    return text_task('Który ułamek jest największy?', best, others[0], others[1])


def decimals(k):
    a = Fraction(R.randint(5, 45), 10)
    b = Fraction(R.randint(2, 35), 10)
    if R.random() < .5:
        return task(k, '%s + %s = ?' % (num(a), num(b)), a + b, a + b + 1)
    a, b = max(a, b) + 1, min(a, b)
    return task(k, '%s − %s = ?' % (num(a), num(b)), a - b, a - b + 1)


# 5. Procenty i życie codzienne
def percent_basics(k):
    p = R.choice([1, 10, 50, 25])
    n = R.choice([100, 200, 300, 400, 500, 600, 800])
    return task(k, 'Ile to %d%% z %d?' % (p, n), n * p // 100, n * p // 10, n // 2 if p != 50 else n // 4)


def percent_of(k):
    p = R.choice([10, 20, 25, 50, 75])
    n = R.choice([20, 40, 60, 80, 120, 160, 200, 240])
    return task(k, 'Ile to %d%% z %d?' % (p, n), Fraction(n * p, 100), n - Fraction(n * p, 100), p)


def shopping(k):
    form = R.randint(0, 2)
    if form == 0:
        price, count = R.randint(2, 6), R.randint(3, 9)
        return task(k, 'Bułka kosztuje %d zł. Ile złotych zapłacisz za %d %s?' % (price, count, 'bułki' if count < 5 else 'bułek'), price * count, price + count)
    if form == 1:
        cost = R.randint(11, 19)
        return task(k, 'Zakupy kosztują %d zł. Płacisz banknotem 20 zł. Ile złotych reszty dostaniesz?' % cost, 20 - cost, cost - 10)
    price = R.choice([40, 80, 120, 200, 240])
    return task(k, 'Bluza kosztuje %d zł. Cenę obniżono o 25%%. Ile złotych kosztuje teraz?' % price, price * 3 // 4, price // 4)


def clock(k):
    if k == 'wpisz':
        h = R.randint(2, 5)
        if R.random() < .5:
            return task(k, 'Ile minut mają %d godziny?' % h if h < 5 else 'Ile minut ma %d godzin?' % h, 60 * h)
        m = R.choice([90, 120, 150, 180])
        return task(k, 'Ile to %d minut w godzinach? Wpisz liczbę, np. 2,5.' % m, Fraction(m, 60))
    h, m, d = R.randint(8, 20), R.choice([25, 35, 40, 45, 50]), R.choice([20, 30, 35, 40, 50])
    end = h * 60 + m + d
    fmt = lambda t: '%d:%02d' % (t // 60, t % 60)
    return text_task('Film zaczyna się o %d:%02d i trwa %d minut. O której się kończy?' % (h, m, d),
                     fmt(end), fmt(end - 60), fmt(end + 10))


CHAPTERS = [
    ('Dodawanie i odejmowanie', [
        ('Dodawanie do 20', 'Przy przekraczaniu dziesiątki uzupełnij najpierw do 10.\nPrzykład: 8 + 5 = 8 + 2 + 3 = 13.', add20),
        ('Odejmowanie do 20', 'Odejmij najpierw do pełnej dziesiątki, potem resztę.\nPrzykład: 13 − 5 = 13 − 3 − 2 = 8.', sub20),
        ('Dodawanie do 100', 'Dodaj osobno dziesiątki i jedności, potem połącz wyniki.\nPrzykład: 47 + 28 = 60 + 15 = 75.', add100),
        ('Odejmowanie do 100', 'Odejmij najpierw dziesiątki, potem jedności.\nPrzykład: 82 − 37 = 82 − 30 − 7 = 45.', sub100)]),
    ('Mnożenie i dzielenie', [
        ('Tabliczka do 5', 'Mnożenie to skrócone dodawanie.\nPrzykład: 4 × 3 = 3 + 3 + 3 + 3 = 12.', mul5),
        ('Tabliczka do 10', 'Kolejność czynników nie zmienia wyniku: 7 × 8 = 8 × 7 = 56.\nPrzy dziewiątce pomóż sobie: 9 × 6 = 60 − 6 = 54.', mul10),
        ('Dzielenie', 'Dzielenie odwraca mnożenie.\nPrzykład: 56 : 8 = 7, bo 7 × 8 = 56.', div),
        ('Przez 10 i 100', 'Mnożąc przez 10, dopisz jedno zero, a przez 100 dwa zera.\nDzieląc przez 10, skreśl jedno zero: 340 : 10 = 34.', tens)]),
    ('Kolejność działań', [
        ('Najpierw mnożenie', 'Mnożenie i dzielenie wykonuj przed dodawaniem i odejmowaniem.\nPrzykład: 2 + 3 × 4 = 2 + 12 = 14.', mul_first),
        ('Nawiasy', 'Działanie w nawiasie wykonuj najpierw.\nPrzykład: (2 + 3) × 4 = 5 × 4 = 20.', brackets),
        ('Od lewej do prawej', 'Dodawanie i odejmowanie wykonuj po kolei od lewej.\nPrzykład: 10 − 4 + 3 = 6 + 3 = 9.', left_right),
        ('Kwadraty liczb', 'Kwadrat liczby to liczba pomnożona przez siebie.\nPrzykład: 7² = 7 × 7 = 49.', squares)]),
    ('Ułamki', [
        ('Połowa i ćwierć', 'Aby obliczyć 1/2 liczby, podziel ją przez 2. Ćwierć, czyli 1/4, to dzielenie przez 4.\nPrzykład: 1/4 z 20 = 20 : 4 = 5.', part),
        ('Ułamek z liczby', 'Podziel liczbę przez mianownik, potem pomnóż przez licznik.\nPrzykład: 3/4 z 20 = 20 : 4 × 3 = 15.', frac_of),
        ('Porównywanie ułamków', 'Przy tym samym mianowniku większy jest ułamek z większym licznikiem: 5/8 > 3/8.\nPrzy tym samym liczniku większy jest ułamek z mniejszym mianownikiem: 1/3 > 1/5.', compare),
        ('Ułamki dziesiętne', 'Dodawaj i odejmuj ułamki dziesiętne jak liczby całkowite, pilnując przecinka.\nPrzykład: 1,5 + 2,3 = 3,8. Wynik wpisz z przecinkiem.', decimals)]),
    ('Procenty i życie codzienne', [
        ('Co to jest procent', 'Procent to setna część: 1% = 1/100.\n50% to połowa, 25% to ćwierć, 10% to dziesiąta część.', percent_basics),
        ('Procent z liczby', '10% liczby to jej dziesiąta część: 10% z 70 = 7.\n20% to dwa razy więcej, czyli 14. 75% to trzy ćwierci.', percent_of),
        ('Zakupy', 'Reszta to zapłacona kwota minus cena.\nCena po obniżce o 25% to 75% ceny: 80 zł − 20 zł = 60 zł.', shopping),
        ('Czas', 'Godzina ma 60 minut. Gdy minut jest 60 lub więcej, zamień 60 minut na godzinę.\nPrzykład: 17:40 + 30 minut = 18:10.', clock)]),
]


def course():
    out = []
    for name, lessons in CHAPTERS:
        ls = [lesson(t, theory, make) for t, theory, make in lessons]
        qs = [l[2][k] for k in (0, 3) for l in ls]
        ls.append(['Sprawdzian · ' + name, 'Przypomnij sobie cztery lekcje. Rozwiąż osiem zadań bez podpowiedzi. Na końcu zobaczysz wynik pierwszych prób.', qs])
        out.append([name, ls])
    return out


if __name__ == '__main__':
    for name, ls in course():
        print('#', name)
        for l in ls:
            print(' ', l[0], '|', ' ; '.join('%s → %s [%s]' % (q[0], q[1], '/'.join(q[2:4])) for q in l[2]))
