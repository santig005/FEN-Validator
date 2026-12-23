import sys
import random as rd
from pathlib import Path
from PyQt5 import uic, QtCore, QtGui
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QLabel, QLineEdit
from PyQt5.QtGui import QIcon, QPixmap,QRegion

from fen_validator import validar

RAIZ = Path(__file__).resolve().parent
PIEZAS = RAIZ / "assets" / "piezas"
ILUSTRACIONES = RAIZ / "assets" / "ilustraciones"

class ejemplo_Gui(QMainWindow):

    def __init__(self):
        super().__init__()
        uic.loadUi(str(RAIZ / "untitled.ui"),self)

        self.Entrada.textChanged.connect(self.validar)
        self.ejemplos.itemAt(0).widget().clicked.connect(self.inicial)
        self.ejemplos.itemAt(1).widget().clicked.connect(self.pastor)
        self.ejemplos.itemAt(2).widget().clicked.connect(self.reinaColor)
        self.ejemplos.itemAt(3).widget().clicked.connect(self.errorcito)

    global piezasPng
    piezasPng = ['bB.png', 'bK.png', 'bN.png', 'bP.png', 'bQ.png', 'bR.png', 'wB.png', 'wK.png', 'wN.png', 'wP.png',
                 'wQ.png', 'wR.png']
    global piezasLetra
    piezasLetra = ["b", "k", "n", "p", "q", "r", "B", "K", "N", "P", "Q", "R"]
    global imagenesCorrecto
    imagenesCorrecto = sorted(ILUSTRACIONES.glob("*.jpg"))

    def inicial(self):
        self.Entrada.setText("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
    def pastor(self):
        self.Entrada.setText("r1bqk1nr/pppp1Qpp/2n5/2b1p3/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 0 4")
    def reinaColor(self):
        self.Entrada.setText("QqQqQqQq/qQqQqQqQ/QqQqQqQq/qQqQqQqQ/QqQqQqQq/qQqQqQqQ/QqQqQqQq/qQqQqQqQ b - - 0 4")
    def errorcito(self):
        self.Entrada.setText("8/6.app/p1n2k2/1fp6/3N#P/1q6/5K2/8 s qk e6 51 1")

    def validar(self,text):
        resultado = validar(text)

        if (resultado.valido):
            self.resultado.setText("¡¡¡Notacion FEN Valida!!!")
            lista = resultado.tablero

            for x in range(8):
                for y in range(8):
                    if (y + x) % 2 == 0:
                        self.tablerito.itemAtPosition(x, y).widget().setStyleSheet(
                            "background-color: rgb(248, 222, 190);")
                        self.tablerito.itemAtPosition(x, y).widget().setFixedSize(55, 46)

                    else:
                        self.tablerito.itemAtPosition(x, y).widget().setStyleSheet(
                            "background-color : rgb(192,105,57);")
                        self.tablerito.itemAtPosition(x, y).widget().setFixedSize(55, 46)

            for l in range(8):
                for t in range(8):
                    if lista[l][t]!=' ':
                        pos=piezasLetra.index(lista[l][t])
                        pixmap1 = QtGui.QPixmap(str(PIEZAS / piezasPng[pos]))
                        pixmap1 = pixmap1.scaled(pixmap1.size().boundedTo(pixmap1.size() / 1.3))
                        self.tablerito.itemAtPosition(l, t).widget().setPixmap(pixmap1)
                        self.tablerito.itemAtPosition(l, t).widget().setAlignment(QtCore.Qt.AlignHCenter)
                    else:
                        self.tablerito.itemAtPosition(l, t).widget().clear()


            numImagen=rd.randint(0,len(imagenesCorrecto)-1)
            pixo = QPixmap(str(imagenesCorrecto[numImagen]))
            pixo = pixo.scaled(256, 256, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation)
            self.errores.setPixmap(pixo)

        else:
            self.errores.setText(resultado.error)
            self.resultado.setText("Notacion FEN Invalida")
            for x in range(8):
                for y in range(8):
                    if (y + x) % 2 == 0:
                        self.tablerito.itemAtPosition(x, y).widget().clear()
                        self.tablerito.itemAtPosition(x, y).widget().setStyleSheet(
                            "background-color: rgb(248, 222, 190);")
                        self.tablerito.itemAtPosition(x, y).widget().setFixedSize(55, 46)


                    else:
                        self.tablerito.itemAtPosition(x, y).widget().clear()
                        self.tablerito.itemAtPosition(x, y).widget().setStyleSheet(
                            "background-color : rgb(192,105,57);")
                        self.tablerito.itemAtPosition(x, y).widget().setFixedSize(55, 46)

if __name__=='__main__':
    app=QApplication(sys.argv)
    GUI=ejemplo_Gui()
    GUI.show()
    sys.exit(app.exec_())
