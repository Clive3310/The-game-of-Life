from PyQt6.QtCore import QLine, Qt, QTimer
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QSlider
from PyQt6.QtGui import QPixmap, QPainter, QColor, QPen, QBrush
import sys
from logic import *


class MWin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.world = [[0 for _ in range(ROWN)] for __ in range(COLN)]
        self.penBorder = QPen(QColor(100, 100, 100), BORDER_WIDTH)
        self.brushDead = QBrush(QColor(200, 200, 200))
        self.brushAlive = QBrush(QColor("black"))
        self.painter = QPainter()
        self.boardSize = COLN * CELL_SIZE + (COLN + 1) * BORDER_WIDTH, ROWN * CELL_SIZE + (ROWN + 1) * BORDER_WIDTH
        self.dim = self.boardSize[0], self.boardSize[1] + BOTTOM_SIZE
        self.lastPos = 0, 0
        self.setup()

    def setup(self):
        self.setGeometry(300, 200, *self.dim)
        self.setFixedSize(*self.dim)
        self.setWindowTitle("Window")

        self.canvasL = QLabel(self)
        self.canvasL.resize(*self.boardSize)

        self.backgroundDown = QLabel(self)
        mp = QPixmap(self.dim[0], BOTTOM_SIZE)
        mp.fill(QColor(100, 200, 100))
        self.backgroundDown.resize(self.dim[0], BOTTOM_SIZE)
        self.backgroundDown.move(0, self.dim[1] - BOTTOM_SIZE)
        self.backgroundDown.setPixmap(mp)

        c = self.dim[1] - (BOTTOM_SIZE + 20) // 2
        self.buttS = QPushButton("Старт", self)
        self.buttS.resize(50, 20)
        self.buttS.move(10, c)
        self.buttS.clicked.connect(self.buttMain)
        self.buttG = QPushButton("Шаг", self)
        self.buttG.resize(40, 20)
        self.buttG.move(70, c)
        self.buttG.clicked.connect(self.nextStep)
        self.buttC = QPushButton("Очистить", self)
        self.buttC.resize(60, 20)
        self.buttC.move(120, c)
        self.buttC.clicked.connect(self.clearWorld)

        self.slider = QSlider(self)
        self.slider.setOrientation(Qt.Orientation.Horizontal)
        self.slider.setMaximumHeight(30)
        self.slider.setGeometry(190, c - 5, self.dim[0] - 200, c + 1)
        self.slider.setMinimum(20)
        self.slider.setMaximum(700)
        self.slider.setValue(700)
        self.slider.valueChanged.connect(lambda x: self.timer.start(self.slider.value()))

        self.drawBoard()

    def buttMain(self):
        if self.buttS.text()[-1] == "т":
            self.startSimulation()
            self.buttS.setText("Стоп")
        else:
            self.stopSimulation()
            self.buttS.setText("Старт")

    def startSimulation(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.nextStep)
        sim_speed = self.slider.value()
        self.timer.start(sim_speed)

    def stopSimulation(self):
        self.timer.stop()

    def clearWorld(self):
        self.world = [[0 for _ in range(ROWN)] for __ in range(COLN)]
        self.drawBoard()

    def drawBoard(self):
        mp = QPixmap(*self.boardSize)
        self.painter.begin(mp)
        self.painter.setPen(self.penBorder)
        for x in range(COLN + 1):
            x = CELL_SIZE * x + BORDER_WIDTH * x
            self.painter.drawLine(QLine(x, 0, x, self.boardSize[1]))
        for y in range(COLN + 1):
            y = CELL_SIZE * y + BORDER_WIDTH * y
            self.painter.drawLine(QLine(0, y, self.boardSize[0], y))

        self.painter.setPen(QPen())
        self.painter.setBrush(self.brushDead)
        for y in range(ROWN):
            yy = CELL_SIZE * y + BORDER_WIDTH * (y + 1)
            for x in range(COLN):
                xx = CELL_SIZE * x + BORDER_WIDTH * (x + 1)
                if self.world[y][x]:
                    self.painter.setBrush(self.brushAlive)
                self.painter.drawRect(xx, yy, CELL_SIZE - 1, CELL_SIZE - 1)
                self.painter.setBrush(self.brushDead)

        self.painter.end()
        self.canvasL.setPixmap(mp)

    def changeWorld(self, moving: bool):
        if QApplication.instance().mouseButtons() == Qt.MouseButton.LeftButton:
            a0 = self.cursor().pos()
            ax, ay = a0.x() - self.x(), a0.y() - self.y() - 30  # Высота верхушки окна
            x, y = ax // (CELL_SIZE + BORDER_WIDTH), ay // (CELL_SIZE + BORDER_WIDTH)
            if not 0 <= x < ROWN or not 0 <= y < COLN or (x, y) == self.lastPos and moving:
                return

            self.world[y][x] = 1 - self.world[y][x]
            self.lastPos = x, y
            self.drawBoard()

    def mousePressEvent(self, a0):
        self.changeWorld(False)

    def mouseMoveEvent(self, a0):
        self.changeWorld(True)

    def nextStep(self):
        self.world = nextstep(self.world)
        self.drawBoard()


def main():
    app = QApplication(sys.argv)
    win = MWin()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
