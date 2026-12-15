import QtQuick
import Quickshell
import Quickshell.Io
import qs.Commons
import qs.Commons as Commons
import qs.Ui

// Omarchy counterpart of macos/KnobPilotMenu: knob and daemon state in the bar, and a panel with the
// daemon controls. The Mac app's settings panes are left out: this computer does not need them.
Panel {
  id: root
  moduleName: "io.github.hasanemretonguc.knobpilot"
  ipcTarget: "io.github.hasanemretonguc.knobpilot"
  implicitWidth: button.implicitWidth
  implicitHeight: button.implicitHeight

  property var status: null            // the daemon's `status` reply, null while it does not answer
  property bool answered: false        // a first status round has finished
  property string unitActive: ""       // systemd ActiveState
  property string unitFile: ""         // systemd UnitFileState, "" when the service is not installed
  property var pages: []               // the knob's switchable pages: { name, title, on }
  property string pagesError: ""

  readonly property bool reachable: status !== null
  readonly property bool linked: reachable && status.connected === true
  readonly property var battery: reachable && status.knob_battery ? status.knob_battery : null

  readonly property color foreground: bar ? bar.foreground : Commons.Color.foreground
  readonly property color dim: Qt.darker(foreground, 1.5)
  readonly property color urgent: bar ? bar.urgent : Commons.Color.urgent
  readonly property string fontFamily: bar ? bar.fontFamily : Style.font.family

  readonly property string knobLine: {
    if (!reachable) return answered ? "Daemon not running" : "…"
    if (!linked) return "Disconnected"
    var via = status.link === "usb" ? "USB" : status.link === "wifi" ? "Wi-Fi" : "?"
    var s = "Connected via " + via
    if (battery && battery.pct >= 0) s += ", battery " + battery.pct + "%"
    return s
  }

  readonly property string serviceLine: {
    if (unitFile === "") return "Not installed (run scripts/install-linux.sh)"
    return unitActive + (unitFile === "enabled" ? ", starts at login" : ", does not start at login")
  }

  function refresh() {
    daemon.request({ op: "status" }, 2000, function(r) {
      root.status = r
      root.answered = true
    })
    if (opened && !unitProbe.running) unitProbe.running = true
  }

  // Without `off` this only reads; the knob keeps the setting and answers with the resulting list.
  function syncPages(off) {
    daemon.request(off ? { op: "pages", off: off } : { op: "pages" }, 5000, function(r) {
      root.pagesError = !r ? "Daemon not running." : r.ok !== true ? String(r.error || "Failed.") : ""
      root.pages = r && r.ok === true ? r.pages : []
    })
  }

  function togglePage(name) {
    syncPages(pages.filter(function(p) { return p.name === name ? p.on : !p.on }).map(function(p) { return p.name }))
  }

  function systemctl(verb) {
    if (unitAction.running) return
    unitAction.command = ["systemctl", "--user", verb, "knobpilot.service"]
    unitAction.running = true
  }

  function openLogs() {
    close()
    Quickshell.execDetached(["xdg-terminal-exec", "journalctl", "--user", "-u", "knobpilot", "-n", "200", "-f"])
  }

  onOpenedChanged: if (opened) { refresh(); syncPages() }
  onLinkedChanged: if (opened) syncPages()

  Daemon { id: daemon }

  Timer {
    interval: root.opened ? 3000 : 15000
    running: true
    repeat: true
    triggeredOnStart: true
    onTriggered: root.refresh()
  }

  Process {
    id: unitProbe
    command: ["systemctl", "--user", "show", "knobpilot.service", "-p", "ActiveState", "-p", "UnitFileState"]
    stdout: StdioCollector {
      onStreamFinished: {
        var v = {}
        text.split("\n").forEach(function(line) {
          var i = line.indexOf("=")
          if (i > 0) v[line.slice(0, i)] = line.slice(i + 1)
        })
        root.unitActive = v.ActiveState || ""
        root.unitFile = v.UnitFileState || ""
      }
    }
  }

  Process {
    id: unitAction
    onExited: root.refresh()
  }

  component Line: Item {
    property string label: ""
    property string value: ""
    width: parent.width
    implicitHeight: valueText.implicitHeight
    Text {
      textFormat: Text.PlainText
      text: parent.label
      color: root.dim
      font.family: root.fontFamily
      font.pixelSize: Style.font.body
    }
    Text {
      id: valueText
      textFormat: Text.PlainText
      text: parent.value
      x: Style.space(120)
      width: parent.width - x
      wrapMode: Text.WordWrap
      color: root.foreground
      font.family: root.fontFamily
      font.pixelSize: Style.font.body
    }
  }

  component Action: Button {
    bordered: true
    focusable: true
    foreground: root.foreground
    fontFamily: root.fontFamily
    opacity: enabled ? 1 : 0.4
  }

  BarIconButton {
    id: button
    anchors.fill: parent
    bar: root.bar
    tooltipText: "KnobPilot: " + root.knobLine
    onPressed: root.toggle()
    // A knob: ring with an indicator at 12 o'clock, as in the macOS menu bar.
    iconComponent: Component {
      Item {
        id: glyph
        implicitWidth: button.iconSize
        implicitHeight: button.iconSize
        readonly property color ink: root.answered && !root.reachable ? root.urgent
          : root.linked ? root.barForeground : Qt.darker(root.barForeground, 1.7)
        Rectangle {
          anchors.fill: parent
          radius: width / 2
          color: "transparent"
          border.color: glyph.ink
          border.width: Math.max(1, width * 0.11)
        }
        Rectangle {
          width: Math.max(1, parent.width * 0.13)
          height: parent.height * 0.34
          x: (parent.width - width) / 2
          y: parent.height * 0.17
          radius: width / 2
          color: glyph.ink
        }
      }
    }
  }

  KeyboardPanel {
    id: panel
    anchorItem: button
    owner: root
    bar: root.bar
    open: root.opened
    focusTarget: keys
    contentWidth: panel.fittedContentWidth(Style.space(420))
    contentHeight: panel.fittedContentHeight(column.implicitHeight, Style.space(600))

    FocusScope {
      id: keys
      anchors.fill: parent
      Keys.onEscapePressed: root.close()

      Flickable {
        anchors.fill: parent
        clip: true
        contentWidth: width
        contentHeight: column.implicitHeight
        boundsBehavior: Flickable.StopAtBounds

        Column {
          id: column
          width: parent.width
          spacing: Style.space(10)

          Column {
            width: parent.width
            spacing: Style.space(8)

            Line { label: "Knob"; value: root.knobLine }
            Line { label: "Daemon"; value: root.reachable ? "Running" : "Not running" }
            Line { label: "Service"; value: root.serviceLine }

            PanelSeparator { width: parent.width; foreground: root.foreground }
            PanelSectionHeader {
              text: "Pages on the knob"
              foreground: root.foreground
              fontFamily: root.fontFamily
            }
            Text {
              visible: root.pagesError !== ""
              textFormat: Text.PlainText
              width: parent.width
              wrapMode: Text.WordWrap
              text: root.pagesError
              color: root.urgent
              font.family: root.fontFamily
              font.pixelSize: Style.font.bodySmall
            }
            Grid {
              id: grid
              width: parent.width
              columns: 2
              columnSpacing: Style.space(8)
              rowSpacing: Style.space(8)
              Repeater {
                model: root.pages
                delegate: Action {
                  required property var modelData
                  width: (grid.width - grid.columnSpacing) / 2
                  leftAlign: true
                  iconText: modelData.on ? "\u{F0132}" : "\u{F0131}"
                  text: modelData.title
                  onClicked: root.togglePage(modelData.name)
                }
              }
            }
            Text {
              visible: root.pages.length > 0
              textFormat: Text.PlainText
              width: parent.width
              wrapMode: Text.WordWrap
              text: "Home is always shown. A page switched off leaves the swipe row and the knob's menu."
              color: root.dim
              font.family: root.fontFamily
              font.pixelSize: Style.font.bodySmall
            }
            PanelSeparator { width: parent.width; foreground: root.foreground }

            Row {
              spacing: Style.space(8)
              Action {
                text: root.unitActive === "active" ? "Restart daemon" : "Start daemon"
                enabled: root.unitFile !== "" && !unitAction.running
                onClicked: root.systemctl("restart")
              }
              Action {
                text: "Stop"
                enabled: root.unitActive === "active" && !unitAction.running
                onClicked: root.systemctl("stop")
              }
              Action { text: "Open logs"; onClicked: root.openLogs() }
            }

            Toggle {
              visible: root.unitFile !== ""
              width: parent.width
              label: "Start the daemon at login"
              checked: root.unitFile === "enabled"
              foreground: root.foreground
              fontFamily: root.fontFamily
              titleSize: Style.font.body
              onClicked: root.systemctl(checked ? "disable" : "enable")
            }
          }
        }
      }
    }
  }
}
