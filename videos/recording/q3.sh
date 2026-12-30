#!/bin/sh
exec 9>emu.lock; flock 9
timeout 170 python3 -u img8.py; echo DONE
