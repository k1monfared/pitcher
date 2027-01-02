#!/bin/bash
# boot.sh: start the emulator clean (-read-only) with the same apps, songs and settings as before
cd ~/patreon-media; SDK=~/Android/Sdk; A="$SDK/platform-tools/adb -s emulator-5580"
$A get-state >/dev/null 2>&1 && { echo "already running"; exit 0; }
(setsid nohup $SDK/emulator/emulator -avd imgedt_docs -read-only -no-window -no-audio -no-boot-anim -port 5580 -memory 3072 > clips/emu.log 2>&1 & echo $! > clips/emu.pid)
for i in $(seq 90); do [ "$($A shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = 1 ] && break; sleep 1; done
sleep 2; $A uninstall com.imgedt.app >/dev/null
for a in pitcher-android-v2.6.6 metronome-release ImgEdt-v0.6.0; do $A install -r apk/$a.apk 2>&1 | tail -1; done
for f in "Blue Lantern" "Evening Study" "Quiet Morning"; do $A push "raw/$f.mp3" "/sdcard/Music/$f.mp3" >/dev/null 2>&1; done
$A shell "content call --uri content://media --method scan_volume --arg external_primary >/dev/null; cmd uimode night yes; pm grant com.k1.pitcher android.permission.POST_NOTIFICATIONS; pm grant com.k1monfared.metronome android.permission.POST_NOTIFICATIONS"
python3 clips/setup_p.py | tail -1; python3 clips/map1.py >/dev/null; echo ready
