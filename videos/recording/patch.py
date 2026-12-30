import re
p='/home/k1/patreon-media/build/android/addon/src/main/java/com/k1monfared/metronome/garmin/GarminWatchLink.kt'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("    private val app = IQApp(WATCH_APP_ID)\n","    private val app = IQApp(if (tethered) \"\" else WATCH_APP_ID)\n")
r("ciq.sendMessage(d, app, message) { _, _, status -> if","ciq.sendMessage(d, app, message) { _, _, status -> android.util.Log.i(\"WLINK\", \"send $message -> $status\"); if")
r("ciq.registerForAppEvents(d, app) { from, _, message, _ ->","ciq.registerForAppEvents(d, app) { from, _, message, st0 ->\n                        android.util.Log.i(\"WLINK\", \"got $message $st0\")")
r("ciq.openApplication(d, app) { _, _, status -> if","ciq.openApplication(d, app) { _, _, status -> android.util.Log.i(\"WLINK\", \"open $status\"); if")
r("        if (opened != IQOpenApplicationStatus.APP_IS_ALREADY_RUNNING) delay(OPEN_WAIT_MS)\n","")
open(p,'w').write(s)
