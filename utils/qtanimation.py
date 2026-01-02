from PySide6.QtCore import *
from PySide6.QtWidgets import *
from PySide6.QtGui import *

class Animation:
    SlowFastSlow = QEasingCurve.Type.InOutQuad
    FastSlowFast = QEasingCurve.Type.OutInQuad
    SlowFastFast = QEasingCurve.Type.InQuad
    FastSlowSlow = QEasingCurve.Type.OutQuad

def smoothMovement(widget: QWidget, targetX: int, targetY: int, mode: QEasingCurve.Type, duration: int, event) -> QPropertyAnimation:
    animation = QPropertyAnimation(widget, b"pos")
    animation.setDuration(duration)
    animation.setStartValue(widget.pos())
    animation.setEndValue(QPoint(targetX, targetY))
    animation.setEasingCurve(mode)

    animation.finished.connect(event)
    animation.start()

    return animation
