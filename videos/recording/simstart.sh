cd ~/patreon-media; SDK=~/.Garmin/ConnectIQ/Sdks/connectiq-sdk-lin-9.3.1-2026-12-07-7ab200325/bin; export DISPLAY=:9
kill $(cat sim.pid) 2>/dev/null; sleep 2
nohup $SDK/simulator > sim.log 2>&1 & echo $! > sim.pid; sleep 5
nohup $SDK/monkeydo raw/w.prg fenix847mm > monkeydo.log 2>&1 & echo $! > monkeydo.pid; sleep 7
