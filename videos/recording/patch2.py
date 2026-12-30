import subprocess
B='/home/k1/patreon-media/build/'
def ed(p,*rs):
    s=open(B+p).read()
    for a,b in rs:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(B+p,'w').write(s)
ed('android/addon/src/main/java/com/k1monfared/metronome/garmin/WatchLinkService.kt',('val l = GarminWatchLink(applicationContext)','val l: WatchLink = RelayLink()'))
ed('metronome/source/MetronomeApp.mc',("        // Presets and start or stop from the phone. Without a phone nothing ever arrives.\n","        poll();\n"),
 ("    function onPhoneMessage(","    function poll() as Void { Communications.makeWebRequest(\"http://127.0.0.1:7398/w\", null, {:method => Communications.HTTP_REQUEST_METHOD_GET, :responseType => Communications.HTTP_RESPONSE_CONTENT_TYPE_JSON}, method(:onRelay)); }\n    function onRelay(code as Number, data as Dictionary or String or Null) as Void {\n        if (code != 200) { System.println(\"relay \" + code); }\n        if (data instanceof Dictionary && data[\"m\"] != 0) { Phone.handle(data, metronome); }\n        poll();\n    }\n    function onSent(code as Number, data as Dictionary or String or Null) as Void {}\n\n    function onPhoneMessage("))
ed('metronome/source/Phone.mc',("Communications.transmit(msg, null, new QuietListener());","Communications.makeWebRequest(\"http://127.0.0.1:7398/s\", msg, {:method => Communications.HTTP_REQUEST_METHOD_POST, :headers => {\"Content-Type\" => Communications.REQUEST_CONTENT_TYPE_JSON}, :responseType => Communications.HTTP_RESPONSE_CONTENT_TYPE_JSON}, getApp().method(:onSent));"))
