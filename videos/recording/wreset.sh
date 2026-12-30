cd ~/patreon-media; export DISPLAY=:9; kill $(cat monkeydo.pid) 2>/dev/null; sleep 1
SDK=~/.Garmin/ConnectIQ/Sdks/connectiq-sdk-lin-9.3.1-2026-12-07-7ab200325/bin; (setsid nohup $SDK/monkeydo raw/wr.prg fenix847mm > monkeydo.log 2>&1 & echo $! > monkeydo.pid); sleep 6
