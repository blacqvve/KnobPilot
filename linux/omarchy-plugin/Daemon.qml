import QtQuick
import Quickshell
import Quickshell.Io

// The daemon's socket protocol (same as the `knobpilot` CLI and the macOS menu app): one JSON line in,
// one JSON line out, one connection per request. `done` gets null when the daemon does not answer.
Item {
  id: root

  readonly property string home: Quickshell.env("HOME") + "/.knobpilot"

  function request(payload, timeoutMs, done) {
    call.createObject(root, { payload: payload, timeoutMs: timeoutMs, done: done })
  }

  Component {
    id: call

    Item {
      id: one
      property var payload
      property var done
      property int timeoutMs
      property bool finished: false

      function finish(reply) {
        if (finished) return
        finished = true
        sock.connected = false
        done(reply)
        destroy()
      }

      Socket {
        id: sock
        path: root.home + "/knobpilot.sock"
        parser: SplitParser {
          onRead: function(line) {
            var reply = null
            try { reply = JSON.parse(line) } catch (e) {}
            one.finish(reply)
          }
        }
        onConnectionStateChanged: {
          if (!connected) { one.finish(null); return }
          write(JSON.stringify(one.payload) + "\n")
          flush()
        }
        onError: one.finish(null)
      }

      Timer { interval: one.timeoutMs; running: true; onTriggered: one.finish(null) }

      Component.onCompleted: sock.connected = true
    }
  }
}
