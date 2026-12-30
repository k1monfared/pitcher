#!/bin/sh
exec 9>emu.lock; flock 9
timeout 170 python3 -u img67.py v7; echo DONE
