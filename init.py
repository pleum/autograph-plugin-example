import Autograph
import os

from PySide6.QtCore import QObject, Property, Signal
from PySide6.QtQml import QQmlComponent
from PySide6.QtQuick import QQuickItem

_scriptDir = os.path.dirname(os.path.abspath(__file__))


class SimplePanelQObject(QObject):
    def __init__(self):
        super().__init__()
        self._value = 5.4

    def getValue(self):
        return self._value

    def setValue(self, v):
        if self._value != v:
            self._value = v
            self.valueChanged.emit(self._value)

    valueChanged = Signal(float)
    value = Property(float, getValue, setValue, notify=valueChanged)


class SimplePanel(Autograph.CustomPanel):
    def __init__(self):
        super().__init__()
        self._obj = SimplePanelQObject()

    def createMainItem(self):
        qmlPath = os.path.join(_scriptDir, "SimplePanel.qml")
        engine = Autograph.app.getQmlEngine()
        comp = QQmlComponent(engine, qmlPath)

        if comp.status() == QQmlComponent.Error:
            for err in comp.errors():
                print(f"QML Error: {err}")

        item = comp.createWithInitialProperties({"panel": self._obj})
        if item is None:
            print(
                f"[SimplePanel] Warning: QML creation failed, returning fallback item"
            )
            return QQuickItem()

        return item


def makeSimplePanel():
    return SimplePanel()


_iconPath = os.path.join(_scriptDir, "SimplePanelIcon.svg")

Autograph.app.registerPanelClass(
    makeSimplePanel, "com.autograph.SimplePanel", "Simple Panel", _iconPath, True
)
print("[SimplePanel] Registered ✓")
