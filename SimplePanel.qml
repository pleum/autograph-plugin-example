import QtQuick
import QtQuick.Controls

Control {
        id: root

        // The QObject set from Python containing our properties
        required property QtObject panel

        Text {
                text: "Python property value is %1".arg(root.panel.value)
        }
}
