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
    qs, seen, tries = [], set(), 0
    while len(qs) < n:
        tries += 1
        assert tries < 2000, 'za mało różnych zadań: ' + title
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


# ---- Rozszerzenie 3.6: rozdziały 6–20, razem 100 lekcji w module ----
from math import gcd

SUP = dict(zip('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))


def sup(n):
    return ''.join(SUP[c] for c in str(n))


def signed(n):
    """Liczba ujemna z prawdziwym minusem, w nawiasie przy działaniach."""
    return '−%d' % -n if n < 0 else str(n)


def par(n):
    return '(%s)' % signed(n) if n < 0 else str(n)


def plural(n, one, few, many):
    if n == 1:
        return one
    return few if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else many


def pick3(ans, cands):
    """Zadanie wyboru z gotowymi napisami: odpowiedź i dwie różne złe."""
    out = [c for c in dict.fromkeys(cands) if c != ans][:2]
    assert len(out) == 2, (ans, cands)
    return out


def choice(q, ans, cands):
    w = pick3(ans, cands)
    return text_task(q, ans, w[0], w[1])


# 6. Liczby do 1000
def add1000(k):
    a, b = R.randint(1, 6) * 100 + R.randint(1, 9) * 10, R.randint(1, 3) * 100 + R.randint(1, 9) * 10
    return task(k, '%d + %d = ?' % (a, b), a + b, a + b - 100)


def sub1000(k):
    a, b = R.randint(5, 9) * 100 + R.randint(10, 99), R.randint(1, 4) * 100 + R.randint(10, 99)
    return task(k, '%d − %d = ?' % (a, b), a - b, a - b + 100)


def biggest3(k):
    h = R.randint(1, 8)
    d = R.sample(range(10), 3)
    nums = [h * 100 + d[0] * 10 + d[1], h * 100 + d[1] * 10 + d[0], h * 100 + d[2] * 10 + d[0]]
    nums = list(dict.fromkeys(nums))
    while len(nums) < 3:
        nums.append(nums[-1] + 1)
    best = max(nums)
    return choice('Która liczba jest największa?', str(best), [str(x) for x in nums])


def round10(k):
    n = R.randint(101, 989)
    return task(k, 'Zaokrąglij %d do pełnych dziesiątek.' % n, (n + 5) // 10 * 10, n // 10 * 10 if n % 10 >= 5 else n // 10 * 10 + 10)


# 7. Dzielenie z resztą
def rest(k):
    a, q = R.randint(3, 9), R.randint(2, 9)
    r = R.randint(1, a - 1)
    return task(k, 'Ile wynosi reszta z dzielenia %d : %d?' % (a * q + r, a), r, q)


def quotient(k):
    a, q = R.randint(3, 9), R.randint(2, 9)
    r = R.randint(1, a - 1)
    return task(k, '%d : %d = ? i reszta %d. Podaj wynik bez reszty.' % (a * q + r, a, r), q, q + 1)


def boxes(k):
    n = R.randint(13, 59)
    return task(k, 'Masz %d %s. W pudełku mieści się 6. Ile pełnych pudełek zapełnisz?' % (n, plural(n, 'jajko', 'jajka', 'jajek')), n // 6, n // 6 + 1)


def sweets(k):
    c = R.randint(3, 6)
    n = c * R.randint(3, 8) + R.randint(1, c - 1)
    return task(k, 'Dzielisz %d %s po równo między %d dzieci. Ile cukierków zostanie?' % (n, plural(n, 'cukierek', 'cukierki', 'cukierków'), c), n % c, n // c)


# 8. Mnożenie większych liczb
def two_by_one(k):
    a, b = R.randint(12, 49), R.randint(3, 9)
    return task(k, '%d × %d = ?' % (a, b), a * b, a * b - 10)


def tens_mul(k):
    a, b = R.randint(2, 9), R.randint(2, 9)
    return task(k, '%d × %d = ?' % (a * 10, b), a * b * 10, a * b)


def by11(k):
    a = R.randint(12, 45)
    return task(k, '%d × 11 = ?' % a, a * 11, a * 10)


def double_half(k):
    n = R.randint(13, 99)
    if R.random() < .5:
        return task(k, 'Podwój liczbę %d.' % n, 2 * n, n + 2)
    n *= 2
    return task(k, 'Ile to połowa z %d?' % n, n // 2, n // 4 if n % 4 == 0 else n // 2 + 1)


# 9. Podzielność
def div_by(k, d):
    good = d * R.randint(11, 60)
    bad = []
    while len(bad) < 2:
        x = good + R.randint(1, d - 1) + d * R.randint(0, 9)
        if x % d and x not in bad:
            bad.append(x)
    return text_task('Która liczba jest podzielna przez %d?' % d, str(good), str(bad[0]), str(bad[1]))


def nwd(k):
    g = R.randint(2, 9)
    x, y = R.sample([1, 2, 3, 4, 5, 7], 2)
    while gcd(x, y) != 1:
        x, y = R.sample([1, 2, 3, 4, 5, 7], 2)
    return task(k, 'NWD(%d, %d) = ?' % (g * x, g * y), g, g * x * y)


def nww(k):
    a, b = R.sample(range(2, 11), 2)
    l = a * b // gcd(a, b)
    return task(k, 'NWW(%d, %d) = ?' % (a, b), l, a * b if a * b != l else l * 2)


# 10. Liczby ujemne (zawsze wybór: klawiatura liczbowa iOS nie ma minusa)
def neg_add(k):
    a, b = R.randint(-9, -1), R.randint(1, 12)
    ans = a + b
    return choice('%s + %d = ?' % (par(a), b), signed(ans), [signed(-ans), signed(ans + 2), signed(ans - 2)])


def neg_sub(k):
    a, b = R.randint(1, 9), R.randint(5, 15)
    ans = a - b
    return choice('%d − %d = ?' % (a, b), signed(ans), [signed(-ans), signed(ans - 2), signed(ans + 1)])


def neg_min(k):
    nums = R.sample(range(-12, 6), 3)
    return choice('Która liczba jest najmniejsza?', signed(min(nums)), [signed(x) for x in nums])


def temperature(k):
    t, d = R.randint(-9, -2), R.randint(3, 12)
    ans = t + d
    return choice('Rano było %s°C, a w południe o %d stopni cieplej. Ile stopni było w południe?' % (signed(t), d),
                  signed(ans) + '°C', [signed(-ans) + '°C', signed(t - d) + '°C', signed(ans + 1) + '°C'])


# 11. Ułamki zwykłe
def frac_add_same(k):
    d = R.randint(5, 12)
    a, b = R.randint(1, d - 2), 1
    b = R.randint(1, d - 1 - a)
    return choice('%d/%d + %d/%d = ?' % (a, d, b, d), '%d/%d' % (a + b, d), ['%d/%d' % (a + b, 2 * d), '%d/%d' % (a * b, d) if a * b != a + b else '%d/%d' % (a + b + 1, d), '%d/%d' % (a + b - 1, d)])


def frac_sub_same(k):
    d = R.randint(5, 12)
    a = R.randint(3, d - 1)
    b = R.randint(1, a - 1)
    return choice('%d/%d − %d/%d = ?' % (a, d, b, d), '%d/%d' % (a - b, d), ['%d/0' % (a - b) if False else '%d/%d' % (a + b, d), '%d/%d' % (a - b + 1, d), '%d/%d' % (a - b, 2 * d)])


def simplify(k):
    f = Fraction(R.randint(1, 4), R.randint(5, 9))
    m = R.randint(2, 4)
    while f.denominator * m > 40:
        m -= 1
    q = '%d/%d' % (f.numerator * m, f.denominator * m)
    return choice('Skróć ułamek %s.' % q, '%d/%d' % (f.numerator, f.denominator),
                  ['%d/%d' % (f.numerator * m, f.denominator), '%d/%d' % (f.numerator + 1, f.denominator), '%d/%d' % (f.numerator, f.denominator + 1)])


def expand(k):
    a, d = R.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5), (3, 5)])
    m = R.randint(2, 5)
    return task(k, 'Uzupełnij: %d/%d = ?/%d' % (a, d, d * m), a * m, a + m)


# 12. Ułamki dziesiętne w praktyce
def dec_mul(k):
    x = Fraction(R.randint(11, 99), 10)
    if R.random() < .5:
        return task(k, '%s × 10 = ?' % num(x), x * 10, x * 100)
    return task(k, '%s × 100 = ?' % num(x), x * 100, x * 10)


def dec_div(k):
    n = R.randint(11, 99)
    while n % 10 == 0:
        n = R.randint(11, 99)
    return task(k, '%d : 10 = ?' % n, Fraction(n, 10), Fraction(n, 100))


def frac_to_dec(k):
    a, d = R.choice([(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (1, 10), (3, 10)])
    ans = Fraction(a, d)
    return task(k, 'Zapisz %d/%d jako ułamek dziesiętny.' % (a, d), ans, Fraction(a, 10) if d != 10 else Fraction(a, 100), Fraction(d, 10))


def dec_biggest(k):
    a = R.randint(2, 8)
    b = R.randint(1, 9)
    while b == a:
        b = R.randint(1, 9)
    c = R.randint(1, 9)
    nums = ['0,%d' % a, '0,%d%d' % (b, c), '0,%d0%d' % (b, c)]
    best = max(nums, key=lambda t: Fraction(t.replace(',', '.')))
    return choice('Która liczba jest największa?', best, nums)


# 13. Procenty w praktyce
def price_up(k):
    p = R.choice([10, 20, 25, 50])
    n = R.choice([40, 60, 80, 120, 200])
    return task(k, 'Cena %d zł wzrosła o %d%%. Ile złotych wynosi teraz?' % (n, p), n + n * p // 100, n * p // 100)


def price_down(k):
    p = R.choice([10, 20, 25, 50])
    n = R.choice([40, 60, 80, 120, 200])
    return task(k, 'Cena %d zł spadła o %d%%. Ile złotych wynosi teraz?' % (n, p), n - n * p // 100, n + n * p // 100)


def what_percent(k):
    b = R.choice([20, 25, 50, 200])
    a = b * R.choice([1, 2, 3]) // 4 if b != 25 else R.choice([5, 10, 15, 20])
    return task(k, '%d z %d to ile procent?' % (a, b), Fraction(100 * a, b), a)


def pct_frac(k):
    p, f = R.choice([(50, '1/2'), (25, '1/4'), (75, '3/4'), (20, '1/5'), (10, '1/10'), (40, '2/5')])
    return choice('%d%% to jaki ułamek?' % p, f, ['1/%d' % p, '%d/10' % (p // 10) if p % 10 == 0 and f != '%d/10' % (p // 10) else '1/3', '2/3', '1/8'])


# 14. Jednostki
def meters(k):
    if R.random() < .5:
        m = R.randint(2, 9)
        return task(k, 'Ile centymetrów mają %d m?' % m if m < 5 else 'Ile centymetrów ma %d m?' % m, m * 100, m * 10)
    c = R.randint(11, 99) * 10
    return task(k, 'Ile to %d cm w metrach?' % c, Fraction(c, 100), Fraction(c, 10))


def grams(k):
    kg = Fraction(R.randint(2, 9), 2)
    return task(k, 'Ile gramów ma %s kg?' % num(kg), kg * 1000, kg * 100)


def liters(k):
    l = Fraction(R.randint(1, 8), 4)
    return task(k, 'Ile mililitrów ma %s l?' % num(l), l * 1000, l * 100)


def seconds(k):
    m = R.randint(2, 9)
    return task(k, 'Ile sekund %s %d %s?' % ('mają' if m < 5 else 'ma', m, plural(m, 'minuta', 'minuty', 'minut')), 60 * m, 100 * m)


# 15. Obwód i pole
def rect_perim(k):
    a, b = R.randint(2, 12), R.randint(2, 9)
    return task(k, 'Prostokąt ma boki %d cm i %d cm. Ile centymetrów ma obwód?' % (a, b), 2 * (a + b), a * b if a * b != 2 * (a + b) else a + b)


def rect_area(k):
    a, b = R.randint(2, 12), R.randint(2, 9)
    return task(k, 'Prostokąt ma boki %d cm i %d cm. Ile cm² ma pole?' % (a, b), a * b, 2 * (a + b) if a * b != 2 * (a + b) else a + b)


def square(k):
    a = R.randint(2, 12)
    if R.random() < .5:
        return task(k, 'Kwadrat ma bok %d cm. Ile centymetrów ma obwód?' % a, 4 * a, a * a if a != 4 else 2 * a)
    return task(k, 'Kwadrat ma bok %d cm. Ile cm² ma pole?' % a, a * a, 4 * a if a != 4 else 2 * a)


def tri_perim(k):
    a, b, c = R.randint(3, 9), R.randint(3, 9), R.randint(3, 9)
    while a + b <= c or a + c <= b or b + c <= a:
        a, b, c = R.randint(3, 9), R.randint(3, 9), R.randint(3, 9)
    return task(k, 'Trójkąt ma boki %d cm, %d cm i %d cm. Ile centymetrów ma obwód?' % (a, b, c), a + b + c, a * b)


# 16. Kąty
def third_angle(k):
    a, b = R.randint(30, 80), R.randint(30, 80)
    return task(k, 'Dwa kąty trójkąta mają %d° i %d°. Ile stopni ma trzeci kąt?' % (a, b), 180 - a - b, 360 - a - b)


def to_right(k):
    a = R.randint(15, 80)
    return task(k, 'Ile stopni brakuje kątowi %d° do kąta prostego?' % a, 90 - a, 180 - a)


def adjacent(k):
    a = R.randint(25, 160)
    return task(k, 'Kąty przyległe mają razem 180°. Jeden ma %d°. Ile stopni ma drugi?' % a, 180 - a, 90 - a if a < 90 else 360 - a)


def sides(k):
    name, n = R.choice([('trójkąt', 3), ('czworokąt', 4), ('pięciokąt', 5), ('sześciokąt', 6), ('siedmiokąt', 7), ('ośmiokąt', 8), ('dziewięciokąt', 9), ('dziesięciokąt', 10), ('kwadrat', 4)])
    return task(k, 'Ile boków ma %s?' % name, n, n + 1, n - 1)


# 17. Równania
def eq_plus(k):
    x, a = R.randint(2, 40), R.randint(3, 30)
    return task(k, 'x + %d = %d. Ile wynosi x?' % (a, x + a), x, x + 2 * a)


def eq_minus(k):
    x, a = R.randint(10, 60), R.randint(3, 9)
    return task(k, 'x − %d = %d. Ile wynosi x?' % (a, x - a), x, x - 2 * a)


def eq_times(k):
    x, a = R.randint(2, 9), R.randint(2, 9)
    return task(k, '%d × x = %d. Ile wynosi x?' % (a, a * x), x, a * x * a)


def eq_div(k):
    x, a = R.randint(2, 9), R.randint(2, 9)
    return task(k, 'x : %d = %d. Ile wynosi x?' % (a, x), a * x, x + a)


# 18. Potęgi i pierwiastki
def cubes(k):
    n = R.choice([1, 2, 3, 4, 5, 6, 10])
    return task(k, '%d%s = ?' % (n, sup(3)), n ** 3, 3 * n, n * n + 1)


def roots(k):
    n = R.randint(2, 12)
    return task(k, '√%d = ?' % (n * n), n, n * n // 2 if n * n // 2 != n else n + 1)


def powers(k):
    b, e = R.choice([(2, 3), (2, 4), (2, 5), (2, 6), (10, 2), (10, 3), (3, 3), (5, 2)])
    return task(k, '%d%s = ?' % (b, sup(e)), b ** e, b * e)


def bigger_power(k):
    opts = R.sample([(2, 5), (5, 2), (3, 3), (2, 4), (4, 3), (6, 2), (3, 2), (2, 3)], 3)
    while len({b ** e for b, e in opts}) < 3:
        opts = R.sample([(2, 5), (5, 2), (3, 3), (2, 4), (4, 3), (6, 2), (3, 2), (2, 3)], 3)
    txt = ['%d%s' % (b, sup(e)) for b, e in opts]
    best = txt[max(range(3), key=lambda i: opts[i][0] ** opts[i][1])]
    return choice('Która liczba jest największa?', best, txt)


# 19. Średnia i dane
def mean(k, n):
    while True:
        nums = [R.randint(2, 20) for _ in range(n)]
        if sum(nums) % n == 0 and len(set(nums)) > 1:
            break
    return task(k, 'Średnia liczb %s = ?' % ', '.join(map(str, nums)), sum(nums) // n, sum(nums))


def spread(k):
    nums = R.sample(range(3, 40), 4)
    return task(k, 'Ile wynosi różnica między największą a najmniejszą z liczb %s?' % ', '.join(map(str, nums)), max(nums) - min(nums), max(nums))


def median(k):
    nums = R.sample(range(1, 30), 5)
    srt = sorted(nums)
    return task(k, 'Mediana liczb %s = ?' % ', '.join(map(str, nums)), srt[2], nums[2] if nums[2] != srt[2] else srt[1])


# 20. Zadania tekstowe
def speed(k):
    v, t = R.choice([10, 12, 15, 20]), R.randint(2, 4)
    return task(k, 'Rower jedzie %d km/h. Ile kilometrów przejedzie w %d godziny?' % (v, t), v * t, v + t)


def trip(k):
    t = R.randint(2, 8)
    return task(k, 'Samochód jedzie 60 km/h. Ile godzin zajmie mu przejechanie %d km?' % (60 * t), t, 60 * t // 10)


def savings(k):
    w, n = R.choice([5, 10, 15, 20]), R.randint(4, 10)
    return task(k, 'Odkładasz %d zł tygodniowo. Po ilu tygodniach uzbierasz %d zł?' % (w, w * n), n, n + 1)


def share(k):
    p, e = R.randint(2, 6), R.randint(5, 25)
    return task(k, 'Dzielicie %d zł po równo na %d %s. Ile złotych dostanie każda osoba?' % (p * e, p, plural(p, 'osobę', 'osoby', 'osób')), e, p * e - e)


CHAPTERS += [
    ('Liczby do 1000', [
        ('Dodawanie setek', 'Dodaj osobno setki, dziesiątki i jedności.\nPrzykład: 340 + 250 = 500 + 90 = 590.', add1000),
        ('Odejmowanie setek', 'Odejmij najpierw setki, potem resztę.\nPrzykład: 725 − 312 = 425 − 12 = 413.', sub1000),
        ('Porównywanie liczb', 'Porównuj od lewej: najpierw setki, potem dziesiątki, na końcu jedności.\nPrzykład: 482 > 428, bo 8 dziesiątek to więcej niż 2.', biggest3),
        ('Zaokrąglanie', 'Patrz na cyfrę jedności. Od 5 w górę zaokrąglasz w górę, poniżej 5 w dół.\nPrzykład: 247 ≈ 250, 243 ≈ 240.', round10)]),
    ('Dzielenie z resztą', [
        ('Reszta', 'Reszta to to, co zostaje po podzieleniu. Jest zawsze mniejsza od dzielnika.\nPrzykład: 17 : 5 = 3 i reszta 2, bo 3 × 5 = 15.', rest),
        ('Wynik bez reszty', 'Szukasz największej liczby, która pomnożona przez dzielnik nie przekroczy dzielnej.\nPrzykład: 29 : 4 = 7 i reszta 1.', quotient),
        ('Pełne pudełka', 'W zadaniach o pudełkach liczy się tylko pełne. Reszta zostaje poza nimi.\nPrzykład: 20 jajek po 6 to 3 pełne pudełka.', boxes),
        ('Dzielenie po równo', 'Gdy dzielisz po równo, reszta zostaje niepodzielona.\nPrzykład: 23 cukierki dla 4 dzieci: każde po 5, zostają 3.', sweets)]),
    ('Mnożenie większych liczb', [
        ('Dwucyfrowa razy jednocyfrowa', 'Pomnóż osobno dziesiątki i jedności, potem dodaj.\nPrzykład: 23 × 4 = 80 + 12 = 92.', two_by_one),
        ('Pełne dziesiątki', 'Pomnóż bez zera, a zero dopisz na końcu.\nPrzykład: 30 × 7 = 3 × 7 = 21, czyli 210.', tens_mul),
        ('Razy 11', 'Mnożenie przez 11 to razy 10 i jeszcze raz liczba.\nPrzykład: 23 × 11 = 230 + 23 = 253.', by11),
        ('Podwajanie i połowa', 'Podwoić znaczy pomnożyć przez 2, połowa to dzielenie przez 2.\nPrzykład: 2 × 37 = 74, połowa ze 74 to 37.', double_half)]),
    ('Podzielność', [
        ('Przez 2, 5 i 10', 'Przez 2 dzielą się liczby parzyste. Przez 5 te z cyfrą jedności 0 lub 5. Przez 10 te z zerem na końcu.', lambda k: div_by(k, R.choice([2, 5, 10]))),
        ('Przez 3 i 9', 'Liczba dzieli się przez 3, gdy suma jej cyfr dzieli się przez 3. Tak samo dla 9.\nPrzykład: 252 → 2 + 5 + 2 = 9.', lambda k: div_by(k, R.choice([3, 9]))),
        ('NWD', 'NWD to największy wspólny dzielnik dwóch liczb.\nPrzykład: NWD(12, 18) = 6, bo 6 dzieli obie liczby.', nwd),
        ('NWW', 'NWW to najmniejsza wspólna wielokrotność.\nPrzykład: NWW(4, 6) = 12, bo 12 dzieli się przez 4 i przez 6.', nww)]),
    ('Liczby ujemne', [
        ('Dodawanie', 'Na osi liczbowej dodawanie to krok w prawo.\nPrzykład: (−3) + 5 = 2.', neg_add),
        ('Odejmowanie', 'Odejmowanie to krok w lewo. Możesz przejść poniżej zera.\nPrzykład: 4 − 7 = −3.', neg_sub),
        ('Porównywanie', 'Im dalej w lewo na osi, tym liczba mniejsza.\nPrzykład: −8 < −2 < 0 < 3.', neg_min),
        ('Temperatura', 'Ocieplenie to dodawanie, ochłodzenie to odejmowanie.\nPrzykład: −5°C i o 8 stopni cieplej to 3°C.', temperature)]),
    ('Działania na ułamkach', [
        ('Dodawanie', 'Przy tym samym mianowniku dodaj liczniki, a mianownik zostaw.\nPrzykład: 2/7 + 3/7 = 5/7.', frac_add_same),
        ('Odejmowanie', 'Przy tym samym mianowniku odejmij liczniki, a mianownik zostaw.\nPrzykład: 5/9 − 2/9 = 3/9.', frac_sub_same),
        ('Skracanie', 'Podziel licznik i mianownik przez tę samą liczbę.\nPrzykład: 6/8 = 3/4, bo obie liczby dzielimy przez 2.', simplify),
        ('Rozszerzanie', 'Pomnóż licznik i mianownik przez tę samą liczbę.\nPrzykład: 2/3 = 8/12, bo mnożymy przez 4.', expand)]),
    ('Ułamki dziesiętne w praktyce', [
        ('Razy 10 i 100', 'Mnożąc przez 10, przesuń przecinek o jedno miejsce w prawo, przez 100 o dwa.\nPrzykład: 3,7 × 10 = 37.', dec_mul),
        ('Przez 10', 'Dzieląc przez 10, przesuń przecinek o jedno miejsce w lewo.\nPrzykład: 45 : 10 = 4,5.', dec_div),
        ('Zamiana ułamków', 'Rozszerz ułamek do dziesiątych lub setnych.\nPrzykład: 1/4 = 25/100 = 0,25. 1/2 = 0,5.', frac_to_dec),
        ('Porównywanie', 'Dopisz zera, aby liczby miały tyle samo cyfr po przecinku.\nPrzykład: 0,5 = 0,50 > 0,45.', dec_biggest)]),
    ('Procenty w praktyce', [
        ('Podwyżka', 'Oblicz procent ceny i dodaj go do ceny.\nPrzykład: 80 zł i 25% więcej: 80 + 20 = 100 zł.', price_up),
        ('Obniżka', 'Oblicz procent ceny i odejmij go od ceny.\nPrzykład: 60 zł i 10% mniej: 60 − 6 = 54 zł.', price_down),
        ('Jaki to procent', 'Zapisz ułamek i rozszerz go do setnych.\nPrzykład: 10 z 50 = 10/50 = 20/100 = 20%.', what_percent),
        ('Procent jako ułamek', 'Procent to ułamek o mianowniku 100. Potem skróć.\nPrzykład: 75% = 75/100 = 3/4.', pct_frac)]),
    ('Jednostki', [
        ('Metry i centymetry', '1 m = 100 cm.\nPrzykład: 3 m = 300 cm, a 250 cm = 2,5 m.', meters),
        ('Kilogramy i gramy', '1 kg = 1000 g.\nPrzykład: 1,5 kg = 1500 g.', grams),
        ('Litry i mililitry', '1 l = 1000 ml.\nPrzykład: 0,25 l = 250 ml, czyli szklanka.', liters),
        ('Minuty i sekundy', '1 minuta = 60 sekund.\nPrzykład: 3 minuty = 180 sekund.', seconds)]),
    ('Obwód i pole', [
        ('Obwód prostokąta', 'Obwód to suma wszystkich boków: 2 × (a + b).\nPrzykład: boki 5 cm i 3 cm → 16 cm.', rect_perim),
        ('Pole prostokąta', 'Pole prostokąta to a × b, w centymetrach kwadratowych.\nPrzykład: 5 cm × 3 cm = 15 cm².', rect_area),
        ('Kwadrat', 'Kwadrat ma cztery równe boki. Obwód: 4 × a. Pole: a × a.\nPrzykład: bok 6 cm → obwód 24 cm, pole 36 cm².', square),
        ('Obwód trójkąta', 'Obwód trójkąta to suma trzech boków.\nPrzykład: 3 cm + 4 cm + 5 cm = 12 cm.', tri_perim)]),
    ('Kąty i figury', [
        ('Kąty w trójkącie', 'Kąty trójkąta mają razem 180°.\nPrzykład: 50° i 60° → trzeci kąt 70°.', third_angle),
        ('Kąt prosty', 'Kąt prosty ma 90°.\nPrzykład: kątowi 35° brakuje 55° do kąta prostego.', to_right),
        ('Kąty przyległe', 'Kąty przyległe tworzą razem kąt półpełny, czyli 180°.\nPrzykład: 120° i 60°.', adjacent),
        ('Wielokąty', 'Nazwa mówi, ile kątów i boków ma figura: trójkąt 3, czworokąt 4, pięciokąt 5, sześciokąt 6, ośmiokąt 8.', sides)]),
    ('Proste równania', [
        ('x plus liczba', 'Aby znaleźć x, odejmij liczbę od wyniku.\nPrzykład: x + 7 = 12, więc x = 12 − 7 = 5.', eq_plus),
        ('x minus liczba', 'Aby znaleźć x, dodaj liczbę do wyniku.\nPrzykład: x − 4 = 9, więc x = 9 + 4 = 13.', eq_minus),
        ('Mnożenie', 'Aby znaleźć x, podziel wynik przez liczbę.\nPrzykład: 6 × x = 42, więc x = 42 : 6 = 7.', eq_times),
        ('Dzielenie', 'Aby znaleźć x, pomnóż wynik przez liczbę.\nPrzykład: x : 3 = 8, więc x = 8 × 3 = 24.', eq_div)]),
    ('Potęgi i pierwiastki', [
        ('Sześciany', 'Sześcian liczby to liczba pomnożona przez siebie trzy razy.\nPrzykład: 3³ = 3 × 3 × 3 = 27.', cubes),
        ('Pierwiastki', 'Pierwiastek kwadratowy to liczba, która podniesiona do kwadratu daje wynik.\nPrzykład: √49 = 7, bo 7² = 49.', roots),
        ('Potęgi 2 i 10', 'Potęga mówi, ile razy mnożymy liczbę przez siebie.\nPrzykład: 2⁴ = 16, 10³ = 1000.', powers),
        ('Porównywanie potęg', 'Oblicz każdą potęgę, potem porównaj wyniki.\nPrzykład: 2⁵ = 32 > 5² = 25.', bigger_power)]),
    ('Średnia i dane', [
        ('Średnia trzech liczb', 'Średnia to suma liczb podzielona przez ich liczbę.\nPrzykład: (4 + 6 + 8) : 3 = 6.', lambda k: mean(k, 3)),
        ('Średnia czterech liczb', 'Dodaj cztery liczby i podziel przez 4.\nPrzykład: (2 + 4 + 6 + 8) : 4 = 5.', lambda k: mean(k, 4)),
        ('Rozstęp', 'Rozstęp to różnica między największą a najmniejszą liczbą.\nPrzykład: dla 3, 9, 5 rozstęp to 9 − 3 = 6.', spread),
        ('Mediana', 'Mediana to środkowa liczba po ustawieniu liczb od najmniejszej.\nPrzykład: 7, 2, 9, 4, 5 → 2, 4, 5, 7, 9 → mediana 5.', median)]),
    ('Zadania tekstowe', [
        ('Droga', 'Droga = prędkość × czas.\nPrzykład: 15 km/h przez 2 godziny to 30 km.', speed),
        ('Czas jazdy', 'Czas = droga : prędkość.\nPrzykład: 180 km przy 60 km/h to 3 godziny.', trip),
        ('Oszczędzanie', 'Podziel cel przez kwotę odkładaną co tydzień.\nPrzykład: 60 zł po 10 zł tygodniowo to 6 tygodni.', savings),
        ('Podział po równo', 'Podziel kwotę przez liczbę osób.\nPrzykład: 30 zł na 3 osoby to po 10 zł.', share)]),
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
