#!/bin/sh
# one job at a time on the emulator
exec 9>emu.lock; flock 9
timeout 170 python3 -u img67.py v7; echo SEVEN; timeout 170 python3 -u img8.py; echo DONE
