import pytest

from fen_validator import validar

INICIAL = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
PASTOR = "r1bqk1nr/pppp1Qpp/2n5/2b1p3/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 0 4"
REINAS = "QqQqQqQq/qQqQqQqQ/" * 3 + "QqQqQqQq/qQqQqQqQ b - - 0 4"
ERRONEA = "8/6.app/p1n2k2/1fp6/3N#P/1q6/5K2/8 s qk e6 51 1"


def con_detalles(detalles):
    return validar(INICIAL + " " + detalles)


@pytest.mark.parametrize("fen", [INICIAL + " w KQkq - 0 1", PASTOR, REINAS])
def test_ejemplos_validos_de_la_app(fen):
    assert validar(fen).valido


def test_ejemplo_erroneo_de_la_app():
    resultado = validar(ERRONEA)
    assert not resultado.valido
    assert resultado.tablero is None
    assert resultado.error == (
        "En fila 2 se encontro cosa(s) que no va(n) ahí\n[==> '.' 'a' <==]\n"
        "En fila 4 se encontro cosa(s) que no va(n) ahí\n[==> 'f' <==]\n"
        "En fila 5 se encontro cosa(s) que no va(n) ahí\n[==> '#' <==]\n"
    )


def test_tablero_expande_las_casillas_vacias():
    tablero = validar(PASTOR).tablero
    assert [len(fila) for fila in tablero] == [8] * 8
    assert tablero[0] == list("r bqk nr")
    assert tablero[5] == [" "] * 8


@pytest.mark.parametrize("fen, error", [
    ("", "Faltan 7  filas"),
    ("8/8/8/8/8/8/8 w - - 0 1", "Faltan 1  filas"),
    ("8/8/8/8/8/8/8/8/8 w - - 0 1", "Sobran 1 filas"),
    ("8//8/8/8/8/8/8 w - - 0 1", "Alguna(s) fila(s) no tiene(n) información"),
    ("8/8/8/8/8/8/8/ w - - 0 1", "Alguna(s) fila(s) no tiene(n) información"),
    ("8/7/8/8/8/8/8/8 w - - 0 1", "En fila 2 falta(n) 1 casilla(s)\n"),
    ("8/8/8/8/8/8/8/K7k w - - 0 1", "En fila 8 se indica 1 casilla(s) de mas\n"),
    ("9/8/8/8/8/8/8/8 w - - 0 1",
     "En fila 1 se encontro cosa(s) que no va(n) ahí\n[==> '9' <==]\n"),
])
def test_errores_en_las_filas(fen, error):
    assert validar(fen).error == error


@pytest.mark.parametrize("detalles, error", [
    ("w KQkq - 0", "Falta(n) 1 detalle(s) de la partida"),
    ("w KQkq - 0 1 x", "Hay 1 mas detalles de los debidos(5)\n"),
    ("x KQkq - 0 1", "Piezas a mover - erroneo\n"),
    ("w qkQK - 0 1", "Enroques permitidos - erroneo\n"),
    ("w KQkq e4 0 1", "Captura al paso - erroneo\n"),
    ("w KQkq - -1 1", "Ultima captura - erroneo\n"),
    ("w KQkq - 007 1", "Ultima captura - erroneo\n"),
    ("w KQkq - 0 0", "Siguiente jugada - erroneo\n"),
    ("x x x x x", "Piezas a mover - erroneo\nEnroques permitidos - erroneo\n"
                  "Captura al paso - erroneo\nUltima captura - erroneo\n"
                  "Siguiente jugada - erroneo\n"),
])
def test_errores_en_los_detalles(detalles, error):
    assert con_detalles(detalles).error == error


@pytest.mark.parametrize("detalles", [
    "b - - 0 1", "w K - 0 1", "w Qk - 0 1", "w kq - 0 1",
    "b KQkq e3 0 1", "w KQkq d6 0 2", "w - - 50 105",
])
def test_detalles_validos(detalles):
    assert con_detalles(detalles).valido


# Errores corregidos: cada una de estas pruebas fallaba antes del arreglo.

@pytest.mark.parametrize("medias_jugadas", ["51", "99", "100", "150"])
def test_el_contador_de_medias_jugadas_puede_pasar_de_50(medias_jugadas):
    assert con_detalles("w KQkq - " + medias_jugadas + " 120").valido


@pytest.mark.parametrize("detalles, error", [
    ("| KQkq - 0 1", "Piezas a mover - erroneo\n"),
    ("w KQkq e| 0 1", "Captura al paso - erroneo\n"),
])
def test_la_barra_vertical_no_es_un_valor_valido(detalles, error):
    assert con_detalles(detalles).error == error


def test_numeros_seguidos_en_una_fila():
    # FEN escribe ocho casillas vacias como "8", nunca como "44".
    resultado = validar("44/8/8/8/8/8/8/8 w - - 0 1")
    assert resultado.error == "En fila 1 hay numeros seguidos, se deben sumar\n"


def test_posicion_completa_sin_detalles():
    assert validar(INICIAL).error == "Falta(n) 5 detalle(s) de la partida"


@pytest.mark.parametrize("fen, fila", [
    ("8^/8/8/8/8/8/8/8 w - - 0 1", 1),
    ("8/8/8/8/8/8/8/8^ w - - 0 1", 8),
])
def test_el_acento_circunflejo_se_reporta_como_intruso(fen, fila):
    assert validar(fen).error == (
        "En fila " + str(fila) + " se encontro cosa(s) que no va(n) ahí\n[==> '^' <==]\n")


@pytest.mark.parametrize("fen", [
    "8/8/8/8/8/8/8/8 w - - 0 1",                  # sin reyes
    "KK6/8/8/8/8/8/8/PPPPPPPP w KQkq - 0 1",      # dos reyes, peones en la fila 1
    INICIAL + " w KQkq e3 0 1",                   # captura al paso imposible
])
def test_no_revisa_si_la_posicion_es_legal(fen):
    """Limite conocido: solo se valida la notacion."""
    assert validar(fen).valido
