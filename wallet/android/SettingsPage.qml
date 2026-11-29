import QtQuick
import QtQuick.Controls.Basic
import QtQuick.Layouts

ColumnLayout {
    spacing: 12
    Text {
        text: qsTr("Jazyk")
        color: "#30221b"; font.bold: true
    }
    LanguageSwitch { Layout.fillWidth: true }
    Switch {
        id: capture
        visible: Qt.platform.os === "android"
        Layout.fillWidth: true
        text: qsTr("Povolit snímky obrazovky")
        checked: preferences.screenshots
        onToggled: preferences.screenshots = checked
        Accessible.name: text
    }
}
