import QtQuick
import QtQuick.Controls

Control {
        id: root

        // The QObject set from Python containing our properties
        required property QtObject panel

        Column {
                anchors.fill: parent
                anchors.margins: 10
                spacing: 15

                Text {
                        text: "Value: %1".arg(root.panel.value.toFixed(1))
                        font.pixelSize: 16
                        font.bold: true
                }

                // Main slider for value (0-10)
                Row {
                        width: parent.width
                        spacing: 10

                        Text {
                                text: "Slider"
                                anchors.verticalCenter: parent.verticalCenter
                                width: 50
                        }

                        Slider {
                                id: mainSlider
                                width: parent.width - 70
                                from: 0
                                to: 10
                                value: root.panel.value
                                onValueChanged: root.panel.value = value
                                anchors.verticalCenter: parent.verticalCenter
                        }
                }
        }
}
