from rec import *
I='com.imgedt.app'; C='#51bdf3'; U='k1monfared.com/imgedt'
X=(178,539,900); Y=(314,675,1036,1397,1758)
def gal():
    m=sh(f'cmd package resolve-activity --brief {I}').strip().splitlines()[-1]; sh(f'am force-stop {I}'); sh(f'am start --activity-clear-task --activity-new-task -n {m}'); time.sleep(2.5)
    for _ in range(6):
        L=[q for q in nodes() if q[0]]; T={q[0]:q for q in L}
        if 'All photos' in T: break
        n=T.get('NOT NOW') or T.get('ALLOW')
        if n: t(*center(n),1.5)
        elif 'Undo' in T: sh('input keyevent 4'); time.sleep(1.2)
        else: app(I,2.5)
    go('All photos'); time.sleep(.5)
def done(r): r.stop(1.2); compose(r.name,U); sheet(r.name)
def back(w=1.2): sh('input keyevent 4'); time.sleep(w)
def v1():
    gal(); r=Rec('imgedt-1-intro','ImgEdt',C); r.start()
    r.cap('ImgEdt: a photo gallery and editor that keeps your originals',2)
    r.cap('Browse by folder, by album or by date'); t(119,68,1.6); t(339,68,1.8); t(586,68,1.2)
    r.cap('Tap a photo to edit it, and drag a slider'); t(X[2],Y[3],2); t(708,2175,1.2); drag([(252,1756),(760,1756)],16,.1,1); drag([(635,1861),(720,1861)],8,.1,1.2)
    r.cap('The check mark saves it'); t(1017,1651,2)
    r.cap('Undo and redo, now or weeks later'); t(199,68,1.6); t(325,68,1.8)
    r.cap('No ads, no tracking, and no internet permission',2.4); done(r)
def v2():
    gal(); r=Rec('imgedt-2-adjust','ImgEdt',C); r.start()
    r.cap('Open a photo and tap the sliders icon'); t(X[2],Y[1],2); t(708,2175,1.4)
    r.cap('Exposure, contrast, warmth, shadows and more. Scroll for the rest'); drag([(635,1861),(560,1861)],8,.1,.8); drag([(635,1966),(800,1966)],10,.1,1); swipe(100,2040,100,1780,500,1.4)
    r.cap('Hold the photo to compare it with the original'); swipe(540,860,540,860,1500,1.6)
    r.cap('Blur: choose radial or linear, then drag it into place'); t(539,1651,1); t(540,1830,1.4); drag([(540,866),(700,760)],12,.1,1.8)
    r.cap('Curves: drag the points for all channels, or red, green and blue'); t(686,1651,1.4); drag([(307,1028),(307,1100)],10,.2,.8); drag([(773,678),(773,610)],10,.2,1.6)
    r.cap('The check mark saves it. You can change it again any time'); t(1017,1651,2.4); done(r)
def v3():
    gal(); t(X[0],Y[1],2); t(1017,68,1.2); t(820,445,2.5); back()
    gal(); r=Rec('imgedt-3-crop-draw','ImgEdt',C); r.start()
    r.cap('A tilted photo? Open Crop'); t(X[0],Y[1],2); t(372,2175,2)
    r.cap('Auto straightens it from the lines in the photo'); t(852,1838,3)
    r.cap('Or turn the dial yourself'); drag([(540,1960),(600,1960)],10,.1,1); drag([(540,1960),(480,1960)],10,.1,1.2)
    r.cap('Save it with the check mark'); t(1006,2210,2.5)
    r.cap('Now Draw. The Censor brush hides a number plate or a face'); t(540,2175,2); t(774,2084,.8)
    for d in (0,30,60): drag([(172,1578+d),(285,1578+d)],8,.05,.2)
    time.sleep(1)
    r.cap('Arrows, shapes, text and stickers point things out'); t(342,1860,.6); t(314,2084,.8); drag([(820,560),(520,640)],12,.05,1.6)
    r.cap('Check mark to save. Undo still takes it all back'); t(1006,2210,2.4); shot('raw/v3.png'); done(r)
def v4():
    gal(); r=Rec('imgedt-4-albums','ImgEdt',C); r.start()
    r.cap('Hold a photo, then slide across to pick a run of them',1); drag([(X[0],Y[2]),(X[1],Y[2]),(X[2],Y[2])],12,.8,1.6)
    r.cap('Tap Move and choose an album, or make a new one'); t(629,2200,1.8); t(242,1016,1.4)
    r.cap('Type a name for it'); t(540,1146,.8); typ('Road trip',1.2); n=wait('MOVE'); t(*center(n),2.4)
    r.cap('The photos are now in the new album, a real folder on your phone',1.2); t(339,68,3)
    r.cap('Changed your mind? Undo puts every photo back'); t(836,2080,3)
    r.cap('Each album has its own color, shown as a dot in All photos'); t(339,68,2); t(586,68,2.2); done(r)
def v5():
    gal(); t(X[0],Y[3],2); t(540,2040,1.2); sh('input keyevent 123; '+'input keyevent 67;'*26); t(991,2174,2); shot('raw/capclear.png'); back()
    gal(); r=Rec('imgedt-5-tips','ImgEdt',C); r.start()
    r.cap('Tip 1: open the menu to go back to the original, or to your last edit'); t(X[2],Y[1],2); t(1017,68,1.2); t(820,445,2); t(1017,68,1.2); t(820,571,2)
    r.cap('Tip 2: copy your edits from one photo'); t(1017,68,1.2); t(820,697,1.4); n=wait('COPY'); t(*center(n),1.4)
    r.cap('Then paste them onto another'); back(1.4); t(X[1],Y[4],2); t(1017,68,1.2); t(820,823,2.4)
    r.cap('Tip 3: see what a photo stores about you, then delete or scramble it'); back(1.4); t(X[0],Y[3],2); t(1017,68,1); t(820,1075,2.6); n=wait('CLOSE'); t(*center(n),1)
    r.cap('Tip 4: add a caption. It is saved inside the photo'); t(540,2040,1.2); typ('The falls in winter',1); t(991,2174,2.2)
    r.cap('Tip 5: export a backup in Settings before you change phones'); back(1.6); t(810,2200,2.5)
    shot('raw/set.png'); print([(q[0],q[1]) for q in nodes() if q[0]])
    done(r)
import sys
if __name__=="__main__":
    for a in sys.argv[1:]: globals()[a]()
