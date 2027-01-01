## Por qué

Permitir que la tienda ajuste manualmente los precios de dos catálogos independientes.

## Descartado

- Generar los artículos o hacer que un catálogo dependa del otro.
- Modificar archivos existentes o integrar los catálogos ahora.

## Decisiones

- **D1.** Añadir catalogo_mesas.py y catalogo_sillas.py, con 230 tuplas literales por catálogo, y una prueba independiente para cada uno; no cambiar archivos existentes.
- **D2.** En catalogo_mesas.py, ARTICULOS será la única lista: 230 tuplas escritas a mano, una por línea y ordenadas, desde M-001 / Mesa 001 hasta M-230 / Mesa 230; el precio en céntimos será 1000 + 10 × número.
- **D3.** En catalogo_sillas.py, ARTICULOS será la única lista: 230 tuplas escritas a mano, una por línea y ordenadas, desde S-001 / Silla 001 hasta S-230 / Silla 230; el precio en céntimos será 1000 + 10 × número.
- **D4.** Cada catálogo funcionará y se probará por separado, sin generación, funciones ni validación en su código. Las pruebas se llamarán test_catalogo_mesas.py y test_catalogo_sillas.py y se ejecutarán con python3 -m unittest.
- **D5.** La respuesta inicial no identificó el repositorio; una aclaración posterior lo fijó como el repositorio actual.
- **D6.** Cada prueba verificará automáticamente los 230 valores y la estructura literal del fuente, además de cargar su catálogo de forma aislada; los cambios de archivos se revisarán aparte.
- **D7.** Añadir los cuatro archivos al repositorio actual.

## Notas para la implementación

- **54cf66da-02b8-4555-bccd-e25d9695c7cf** · medium · outcome_contract

El contrato de resultados sigue pendiente y no contiene criterios de aceptación redactados. Por ejemplo, no hay un criterio formal que permita rechazar un catálogo con M-100 ausente o con un precio incorrecto, pese a que la respuesta exige comprobar los 230 valores y la estructura.

- **2ac4c3d0-7d9e-4581-afa7-e775d02a4395** · medium · outcome_contract

La definición no explicita el orden de los campos de cada tupla. Por ejemplo, podría interpretarse que («Mesa 001», «M-001», 1010) satisface los valores descritos, aunque la respuesta fija el orden como código, nombre y precio.