"""Validacion sintactica de notaciones FEN con expresiones regulares.

No depende de PyQt: recibe un texto y devuelve un Resultado. Solo revisa que la
notacion este bien escrita, no que la posicion sea legal en una partida real.
"""
import re
from typing import List, NamedTuple, Optional

PIEZA = r"[KkQqRrBbNnPp]"
NUMERO = r"[1-8]"
INTRUSO = r"[^KkQqRrBbNnPp1-8]"

# Siete filas terminadas en "/" y una octava que acaba en el primer espacio.
POSICION = r"^([^\/]+\/){7}[^\/^\s]+"
FILA_CON_SLASH = r"[^\n^\/]+[\/]"
ULTIMA_FILA = r"[\/][^\n^\/^\s]+[\s]"

# Los cinco detalles que siguen a la posicion, en orden.
DETALLES = [
    ("Piezas a mover", r"^[w|b]$"),
    ("Enroques permitidos", r"^(-|K?Q?k?q?)$"),
    ("Captura al paso", r"^(([a-h][3|6])|-)$"),
    ("Ultima captura", r"^([0-9]|[1-4][0-9]|50)$"),
    ("Siguiente jugada", r"^[1-9][0-9]*$"),
]


class Resultado(NamedTuple):
    valido: bool
    error: str
    # 8 filas de 8 casillas (" " es una casilla vacia); None si no es valido.
    tablero: Optional[List[List[str]]]


def validar(fen: str) -> Resultado:
    slashes = fen.count("/")
    if slashes < 7:
        return _invalido("Faltan " + str(7 - slashes) + "  filas")
    if slashes > 7:
        return _invalido("Sobran " + str(slashes - 7) + " filas")

    filas_con_texto = len(re.findall(FILA_CON_SLASH, fen)) + len(re.findall(ULTIMA_FILA, fen))
    posicion = re.match(POSICION, fen)
    if filas_con_texto < 8:
        return _invalido("Alguna(s) fila(s) no tiene(n) información")

    filas = posicion.group().split("/") if posicion else []
    error = "".join(_error_en_fila(i, fila) for i, fila in enumerate(filas, 1))
    error = error or _error_en_detalles(re.findall(r"\s([^\s]+)", fen))
    if error:
        return _invalido(error)
    return Resultado(True, "", [_casillas(fila) for fila in filas])


def _invalido(error: str) -> Resultado:
    return Resultado(False, error, None)


def _error_en_fila(numero: int, fila: str) -> str:
    intrusos = re.findall(INTRUSO, fila)
    if intrusos:
        lista = "".join("'" + intruso + "' " for intruso in intrusos)
        return ("En fila " + str(numero) + " se encontro cosa(s) que no va(n) ahí\n"
                "[==> " + lista + "<==]\n")

    casillas = len(re.findall(PIEZA, fila)) + sum(int(n) for n in re.findall(NUMERO, fila))
    if casillas > 8:
        return "En fila " + str(numero) + " se indica " + str(casillas - 8) + " casilla(s) de mas\n"
    if casillas < 8:
        return "En fila " + str(numero) + " falta(n) " + str(8 - casillas) + " casilla(s)\n"
    return ""


def _error_en_detalles(detalles: List[str]) -> str:
    diferencia = len(detalles) - len(DETALLES)
    if diferencia < 0:
        return "Falta(n) " + str(-diferencia) + " detalle(s) de la partida"
    if diferencia > 0:
        return "Hay " + str(diferencia) + " mas detalles de los debidos(5)\n"
    return "".join(nombre + " - erroneo\n"
                   for (nombre, patron), detalle in zip(DETALLES, detalles)
                   if not re.match(patron, detalle))


def _casillas(fila: str) -> List[str]:
    return list(re.sub(NUMERO, lambda n: " " * int(n.group()), fila))
