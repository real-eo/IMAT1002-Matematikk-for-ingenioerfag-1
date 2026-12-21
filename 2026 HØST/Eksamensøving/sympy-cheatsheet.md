## Gullregelen for `solve()`

##### *Tenk alltid: **Hvilke variabler vil jeg at SymPy skal finne?***
- **Én ukjent variabel**: Ikke bruk liste (eller bruk liste - begge virker).
    ```python
    solve(x**2 - 4, x)
    ```

- **Flere ukjente variabler** (likningssystem): ALLTID bruk liste `[x, y, z]` eller parentes `(x, y, z)`.
    ```python
    solve([likning1, likning2], [x, y])
    ```

- **Vektorlikning** (`Eq(v1, s*v2 + t*v3)`): 
  En vektor med 3 rader er egentlig 3 likninger. Derfor må du alltid sende inn variablene som en liste `[s, t, c]`.
  
  *Hvorfor gikk det galt sist? Da du skrev `solve(expr, c)`, trodde SymPy at \(s\) og \(t\) var kjente konstanter (som \(\pi \) eller \(a\)), og prøvde å uttrykke \(c\) ved hjelp av \(s\) og \(t\). Når du skriver `solve(expr, [c, s, t])`, skjønner SymPy at alle tre skal løses samtidig.*

#### Mal som alltid funker
```python
# MAL: solve([likning1, likning2], [ukjent1, ukjent2])

# 1 likning, 1 ukjent:
solve([Eq(x**2, 9)], [x])                 # -> [(-3,), (3,)]

# Flere likninger / matriselikning (som i oppgaven din):
solve([Eq(v3, s*v1 + t*v2)], [c, s, t])   # -> [(17, 11, -5)]
```
- *Tips: Hvis du bare har uttrykk som er lik \(0\), trenger du ikke skrive `Eq(..., 0)`. SymPy antar alltid = 0 hvis Eq mangler.*

- *Tips: Skriver du `dict=True` inni `solve(..., dict=True)`, får du svaret som en oversiktlig ordbok: `[{c: 17, s: 11, t: -5}]`.*

## Kommandoer
#### Algebra og forenkling
| Kommando | Hva den gjør | Eksempel |
|---|---|---|
| `Symbol(str)` | Returnerer SymPy symbol for strengen i parentesen | `a1 = Symbol("a1")` |
| `symbols(str)` | Returnerer SymPy symboler for sybolenene i parentesen | `c, s, t = symbols("c s t")` |
| `symbols(str, cls=Function)` | Returnerer SymPy symboler for funksjonene i parentesen | `f, y = symbols("f y", cls=Function)` |
| `sympify(streng)` | Konverterer streng til SymPy utrykk | `expr = sympify("x**2 + I")` |
| `factor(uttrykk)` | Faktoriserer polynomer og uttrykk. | `factor(x**2 - 5*x + 6)` \(\rightarrow (x - 2)(x - 3)\) | 
| `expand(uttrykk)` | Ganger ut parenteser. | `expand((x + 2)**3)` |
| `simplify(uttrykk)` | Forenkler brøker, trigonometri og røtter. | `simplify(sin(x)**2 + cos(x)**2)` \(\rightarrow 1\) |
| `apart(brøk)` | Delbrøkoppspaltning *(genialt før integrasjon!)*. | `apart(1 / (x**2 - 1))` |
| `uttrykk.subs(x, verdi)` | Setter inn tall eller bytter ut variabler. | `uttrykk.subs(x, 3)` eller `uttrykk.subs({x: 1, y: 2})` |
| `utrykk.evalf()` | Gjør eksakte svar *(som `sqrt(2)`)* om til desimaltall. | `sol.evalf(4)` *(4 gjeldende siffer)* |


#### Lineær algebra
| Kommando | Hva den gjør | Eksempel |
|---|---|---|
| `Matrix([[...], [...]])` | Lager en matrise *(rad for rad)*. | `A = Matrix([[1, 2], [3, 4]])` |
| `Matrix([...])` | Lager en kolonnevektor. | `v = Matrix([1, 8, 0])` |
| `Matrix.hstack(v1, v2)` | Setter vektorer sammen til en matrise. | `M = Matrix.hstack(v1, v2, v3)` |
| `A.rref()` | Radreduserer til redusert trappeform. | `A.rref()` *(gir: `(matrise, pivot-kolonner)`)* |
| `linsolve()` | Hvis du skal løse \(A\vec{x} = \vec{b}\) og det har uendelig mange løsninger, er `linsolve` enda raskere enn `rref()` | `linsolve((A, b), [x, y, z])` |
| `A.T` | Transponert matrise \(A^{T}\). *(Gull for minste kvadraters metode: `(A.T * A).inv() * A.T * b`)* | `A.T` | 
| `A.det()` | Regner ut determinanten. | `A.det()` |
| `A.inv()` | Finner den inverse matrisen \(A^{-1}\). | `A.inv()` |
| `A.rank()` | Finner rangen til matrisen | `A.rank()` | 
| `A.nullspace()` | Finner basisvektorene for nullrommet: \(\text{Nul } A\). | `A.nullspace()` *(gir liste med vektorer)* |
| `A.columnspace()` | Finner basisvektorene for kolonnerommet \(\text{Col } A\). | `A.columnspace()` |
| `A.eigenvals()` | Finner egenverdiene. | `A.eigenvals()` *(gir: `{egenverdi: multiplisitet, ...}`)* | 
| `A.eigenvects()` | Finner egenverdier og egenvektorer. | `A.eigenvects()` *(gir: `[(egenverdi, multiplisitet, egenvektor), ...]`)* |
| `u.dot(v)` | Prikkprodukt: \(\vec{u} \cdot \vec{v}\). *(Sjekk om vektorer er ortogonale: `u.dot(v) == 0`)*. | `v1.dot(v2)` |
| `u.cross(v)` | Kryssprodukt: \(\vec{u} \times \vec{v}\) for 3D-vektorer. | `v1.cross(v2)` |
| `u.project(v)` | Ortogonal projeksjon av `u` ned på `v`: \(\text{proj}_{\vec{v}}\vec{u}\). | `u.project(v)` |



#### Komplekse tall
| Kommando | Hva den gjør | Eksempel |
|---|---|---|
| `re(z)` | Realdel av et komplekst tall | `re(4 - 2*I)` \(\rightarrow 4\) |
| `im(z)` | Imaginærdel av et komplekst tall | `im(4 - 2*I)` \(\rightarrow -2\) |
| `conjugate(z)` | Komplekskonjugert (\(\={z}\)) | `conjugate(2 + I)` \(\rightarrow 2 - i\) |
| `Abs(z)` | Absoluttverdi \(r\) (også kalt modulus eller polar lengde) | `Abs(4 - 2*I)` \(\rightarrow 2\sqrt{5}\) |
| `arg(z)` | Vinkel eller argument i radianer \(\theta \) | `arg(4 - 2*I)` $\rightarrow -\arctan(\frac{1}{2})$ |
| `rad(int)` | Gjør om `int` grader til radianer | `rad(120)` \(\rightarrow \frac{2\pi }{3}\) |



#### Kalkulus
| Kommando | Hva den gjør | Eksempel |
|---|---|---|
| `diff(f, x)` | Deriverer \(f\) med hensyn på \(x\) | `diff(t**3 * exp(t), t)` |
| `diff(f, x, 2)` | Andrederiverer $f$ med hensyn på $x$ | `diff(sin(x), x, 2)` \(\rightarrow -\sin(x)\) |
| `integrate(f, x)` | Ubestemt integral (\(\int f \, dx\)) | `integrate(x**2, x)` \(\rightarrow \frac{x^{3}}{3}\) |
| `integrate(f, (x, a, b))` | Bestemt integral fra \(a\) til \(b\) | `integrate(x**2, (x, 0, 3))` \(\rightarrow 9\) |
| `limit(f, x, a)` | Grenseverdi: \(\lim_{x \to a} f(x)\). Bruk `oo` for uendelig (\(\infty \)). | `limit(sin(x)/x, x, 0)` | 


#### Differensiallikninger
| Kommando | Hva den gjør | Eksempel |
|---|---|---|
| `y = Function('y')` | Definerer \(y\) som en ukjent funksjon av \(x\). | `y = Function('y')` |
| `diff(y(x), x)` | Den deriverte \(y'(x)\). | `diff(y(x), x)` |
| `diff(y(x), x, 2)` | Den andrederiverte \(y''(x)\). | `diff(y(x), x, 2)` |
| `dsolve(ode, y(x))` | Finner generell løsning (\(y_h + y_p\)). | `sol = dsolve(ode, y(x))` |
| `dsolve([ode1, ode2], ics={...})` | Finner løsning for system av IVP | `dsolve([ode1, ode2], ics={x1(0): 2, x2(0): sqrt(2)})` |  
| `ics={...}` | Legger inn initialbetingelser (startverdier). | `dsolve(ode, ics={y(0): 1, diff(y(x), x).subs(x, 0): 2})` |
| `sol.rhs` | Henter ut høyre side av likningen (`y(x) = ...`). | `y_uttrykk = sol.rhs` | 
| `solve_undetermined_coeffs` | Finner konstanter (\(A, B\)) i partikulærløsning | `solve_undetermined_coeffs(Eq(y_p, template), [A, B], x)` |



## Tips
###
#### Snarvei for initialbetingelser
Du kan skrive `ics={y(0): 1}` direkte i stedet for `y(x).subs(x, 0)`! For derivert startverdi bruker du `diff(y(x), x).subs(x, 0): 2`.

#### Snarvei for å sjekke flervalg
I den andre filen brukte du `.equals()` for å teste svaralternativer. Det er gull verdt på eksamen:
```python
sol.rhs.equals(testAlternative)  # Returnerer True eller False
```

#### Eksempel med `nullspace()`:
```python
A = Matrix([[1, 2, 3], [2, 4, 6]])
basis = A.nullspace()
pprint(basis)  # Skriver ut basisvektorene pent
```


## Eksamens-sjekkliste
1. Bruk `pprint(...)`: Den tegner brøker, matriser og røtter pent i terminalen så du slipper å lese rotete tekst på én linje.
2. Står `solve` og henger? Hvis du har komplekse likninger med \(\sin \), \(\cos \), eller eksponentialfunksjoner og `solve()` ikke finner svaret, bruk `nsolve(likning, x, gjett_verdi)` for å finne numerisk løsning raskt.
3. Brøker: Skriv `Rational(1, 3)` i stedet for `1/3` inni SymPy-uttrykk for å unngå flytetalls-trøbbel.