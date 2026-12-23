# Validador FEN

[English](README.md) | Español

Aplicación de escritorio en PyQt5 que revisa, mientras escribes, una posición de ajedrez en notación
[FEN](https://es.wikipedia.org/wiki/Notaci%C3%B3n_de_Forsyth-Edwards) y dibuja el tablero.
Si el texto tiene errores, no se limita a rechazarlo: indica qué fila o qué campo está mal y por qué.
La validación se basa en expresiones regulares.

![La aplicación muestra como válida la posición del mate del pastor, con su tablero](docs/valid-position.png)

*Ejemplo incluido «Pastor» (mate del pastor).*

![La aplicación indica los caracteres inesperados en las filas 2, 4 y 5 de un FEN inválido](docs/invalid-fen.png)

*Ejemplo incluido «Posicion Erronea»: se listan las filas con caracteres que no corresponden.*

## Cómo ejecutarla

Requiere Python 3.10 o posterior. La aplicación se probó en Windows 11 con Python 3.10.

```bash
git clone --depth 1 https://github.com/santig005/FEN-Validator.git
cd FEN-Validator
python -m venv .venv
.venv\Scripts\activate        # Linux o macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Escribe un FEN o usa uno de los cuatro botones de ejemplo.

## Qué revisa

`rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1`

| Parte | Regla |
| --- | --- |
| Posición | 8 filas separadas por `/`; solo letras de piezas y dígitos del 1 al 8; cada fila suma 8 casillas; sin dígitos seguidos |
| Turno | `w` o `b` |
| Enroques | `-`, o cualquiera de `KQkq` en ese orden |
| Captura al paso | `-`, o una casilla de la fila 3 o 6 |
| Medias jugadas | un entero desde 0, sin ceros a la izquierda |
| Número de jugada | un entero desde 1 |

Las revisiones siguen ese orden: primero las filas, y los otros cinco campos solo cuando la posición está bien escrita.

El validador no depende de la interfaz, así que se puede usar por separado:

```python
>>> from fen_validator import validar
>>> validar("8/7/8/8/8/8/8/8 w - - 0 1").error
'En fila 2 falta(n) 1 casilla(s)\n'
```

## Limitaciones

- **Revisa la notación, no el ajedrez.** Una posición sin reyes, o con peones en la primera fila, se acepta
  si está bien escrita. El ejemplo «Reinas en su color», un tablero lleno de damas, depende de esto.
- No compara unos campos con otros, por ejemplo los enroques con la ubicación de las torres.
- Acepta espacios de más entre los campos.

## Pruebas

Las pruebas cubren el validador, no la ventana, y no necesitan PyQt5.

```bash
pip install pytest
python -m pytest
```

## Estructura del proyecto

```text
app.py              ventana: lee el texto, dibuja el tablero y muestra los errores
fen_validator.py    validación, sin dependencia de Qt
untitled.ui         diseño de la ventana (Qt Designer)
assets/             imágenes de las piezas e ilustraciones que aparecen con un FEN válido
tests/              pruebas del validador
app.spec            receta de PyInstaller para generar un único ejecutable
```

Para generar el ejecutable: `pip install pyinstaller` y luego `pyinstaller app.spec`. Queda en `dist/`.
