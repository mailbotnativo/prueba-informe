---
type: feature
id: 079f37c8-1b63-4ebf-842a-bbb6b0aa8421
solution: PT7d9bbdd31d858209
public_id: PT7d9bbdd31d858209-SPEC-2
status: ready
---
## Descripción y alcance

catalogo_mesas.py tiene la lista ARTICULOS con 230 artículos, de «Mesa 001» a «Mesa 230», cada uno escrito en su propia línea como (código, nombre, precio en céntimos). El código va de M-001 a M-230 y el precio es 1000 más diez veces su número.

catalogo_sillas.py tiene la lista ARTICULOS con 230 artículos, de «Silla 001» a «Silla 230», cada uno escrito en su propia línea como (código, nombre, precio en céntimos). El código va de S-001 a S-230 y el precio es 1000 más diez veces su número.

Ningún artículo se genera con código, porque la tienda corrige cada precio a mano en su línea. Cada catálogo tiene su prueba en su propio fichero, test_catalogo_mesas.py y test_catalogo_sillas.py. Los dos catálogos son independientes: cada uno funciona y se prueba sin el otro, y una persona los revisa por separado. Nada más cambia.

## Criterios de aceptación

### AC1
catalogo_mesas.py tiene la lista ARTICULOS con 230 artículos, de «Mesa 001» a «Mesa 230», cada uno escrito en su propia línea como (código, nombre, precio en céntimos). El código va de M-001 a M-230 y el precio es 1000 más diez veces su número. Ningún artículo se genera con código, porque la tienda corrige cada precio a mano en su línea.
- `test`: small. Una prueba en test_catalogo_mesas.py comprueba que hay 230 líneas de artículo escritas en catalogo_mesas.py, y el código, el nombre y el precio de cada una.

### AC2
catalogo_sillas.py tiene la lista ARTICULOS con 230 artículos, de «Silla 001» a «Silla 230», cada uno escrito en su propia línea como (código, nombre, precio en céntimos). El código va de S-001 a S-230 y el precio es 1000 más diez veces su número. Ningún artículo se genera con código, porque la tienda corrige cada precio a mano en su línea.
- `test`: small. Una prueba en test_catalogo_sillas.py comprueba que hay 230 líneas de artículo escritas en catalogo_sillas.py, y el código, el nombre y el precio de cada una.

### command
```sh
python3 -m unittest
```

### contracts
- none

### effects
- none

### sweep
- none: los cuatro ficheros son nuevos y nadie los usa todavía. Ningún otro archivo cambia.


## Fundamentos

## Specs relacionadas

## Decisiones
- **D1.** Añadir catalogo_mesas.py y catalogo_sillas.py, con 230 tuplas literales por catálogo, y una prueba independiente para cada uno; no cambiar archivos existentes.
- **D2.** En catalogo_mesas.py, ARTICULOS será la única lista: 230 tuplas escritas a mano, una por línea y ordenadas, desde M-001 / Mesa 001 hasta M-230 / Mesa 230; el precio en céntimos será 1000 + 10 × número.
- **D3.** En catalogo_sillas.py, ARTICULOS será la única lista: 230 tuplas escritas a mano, una por línea y ordenadas, desde S-001 / Silla 001 hasta S-230 / Silla 230; el precio en céntimos será 1000 + 10 × número.
- **D4.** Cada catálogo funcionará y se probará por separado, sin generación, funciones ni validación en su código. Las pruebas se llamarán test_catalogo_mesas.py y test_catalogo_sillas.py y se ejecutarán con python3 -m unittest.
- **D5.** La respuesta inicial no identificó el repositorio; una aclaración posterior lo fijó como el repositorio actual.
- **D6.** Cada prueba verificará automáticamente los 230 valores y la estructura literal del fuente, además de cargar su catálogo de forma aislada; los cambios de archivos se revisarán aparte.
- **D7.** Añadir los cuatro archivos al repositorio actual.

## Preguntas abiertas

- [P1] Añadir dos catálogos independientes, catalogo\_mesas.py y catalogo\_sillas.py, con 230 artículos literales en cada lista ARTICULOS, para que la tienda pueda corregir cada precio a mano en su propia línea. Añadir una prueba por catálogo. Solo se añaden esos cuatro ficheros; ninguno de los existentes cambia. — Sin redactar.

- [P2] catalogo\_mesas.py contiene solo ARTICULOS con 230 tuplas literales, una por línea, de M-001 / Mesa 001 a M-230 / Mesa 230, ordenadas por código; el precio entero en céntimos es 1000 más diez veces el número. — Sin redactar.
- [P3] catalogo\_sillas.py contiene solo ARTICULOS con 230 tuplas literales, una por línea, de S-001 / Silla 001 a S-230 / Silla 230, ordenadas por código; el precio entero en céntimos es 1000 más diez veces el número. — Sin redactar.
- [P4] Cada catálogo funciona y se prueba sin el otro; no se genera ningún artículo ni hay funciones o validación en los catálogos. Solo se añaden los cuatro ficheros solicitados y no se modifica ninguno de los existentes. — Sin redactar.

- [P5] ¿En qué repositorio deben añadirse los cuatro ficheros? — Sin redactar.

## Resumen del analista

- Secciones redactadas: ninguna.
- Preguntas abiertas: P1, P2, P3, P4, P5.
- Índice: cobertura 96 %, 2026-12-31T14:36:50.369098+00:00. No se pudieron situar 5 fragmentos.
- Índice: cobertura 96 %, 2026-12-31T14:36:50.369098+00:00. No se pudieron situar 3 fragmentos.
- Índice: cobertura 96 %, 2026-12-31T14:36:50.369098+00:00. No se pudieron situar 4 fragmentos.
- Índice: cobertura 96 %, 2026-12-31T14:36:50.369098+00:00. No se pudieron situar 3 fragmentos.
- Índice: cobertura 96 %, 2026-12-31T14:36:50.369098+00:00. No se pudieron situar 6 fragmentos.
- contracts: sin declaración. effects: sin declaración. sweep: sin declaración.

[Inspección](challenge-digest.md)
