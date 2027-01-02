# Not filmed

All nine pitcher clips are here. One part of one clip could not be shown:

- `pitcher-settings`, "Clear background renders": in pitcher 2.6.6 the button is always greyed out. The Storage sizes read 0 B whatever is stored, because nothing in the app calls `refreshStorage()`. The clip shows the Storage part without pressing it.

Also seen while filming `pitcher-save`: saving as opus with "At the current speed" (0.8x) and "Only the enabled loops" on failed with `java.nio.BufferOverflowException`. The clip saves as mp3, which works.
