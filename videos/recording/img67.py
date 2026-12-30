from ie import *
def allow(): 
    n=find('Allow',True) or find('ALLOW',True)
    if n: print('asked to allow'); t(*center(n),1.2)
def v6():
    gal(); r=Rec('imgedt-6-together','ImgEdt',C); r.start()
    r.cap('Several photos need the same fix? Hold one, then slide to pick more',.8); drag([(X[0],Y[2]),(X[1],Y[2]),(X[2],Y[2])],12,.8,1.4)
    r.cap('Tap "Edit together"'); t(503,2200,2.4)
    r.cap('Change the light and color once, for all of them'); drag([(634,2017),(740,2017)],14,.1,1); drag([(634,2122),(760,2122)],14,.1,1.4)
    r.cap('Blur and curves work the same way'); t(540,1808,1.8); t(687,1808,1.8); t(393,1808,1)
    r.cap('Tap the check mark, and every photo is saved'); t(1006,68,1.5); allow(); time.sleep(3); shot('raw/z_v6.png')
    r.cap('Each one keeps its own original. Open it and undo any time'); 
    if find('Cancel',True): t(73,2200,1)
    t(X[0],Y[2],2.2); t(199,68,2.4); done(r)
def v7():
    gal(); sh('appops set --uid com.imgedt.app MANAGE_MEDIA allow'); print(sh('appops get com.imgedt.app MANAGE_MEDIA').splitlines()[0]); gal(); t(X[1],Y[3],2)
    for _ in range(3):
        n=find('Skip',True)
        if not n: break
        t(*center(n),1)
    t(540,2175,1.6); n=find('Skip',True)
    if n: t(*center(n),1)
    gal(); r=Rec('imgedt-7-text-stickers','ImgEdt',C); r.start()
    r.cap('Open a photo, tap the pencil, then Text'); t(X[2],Y[3],2); t(540,2175,1.6); t(802,2210,1.1); typ('Autumn walk',.6); n=find('DONE',True); t(*center(n),1.2)
    r.cap('Pick a color, a style, a font and an alignment'); t(439,1860,1); t(219,1970,1.2); t(372,1970,1.3)
    r.cap('Drag the text into place, and pull a handle to resize it'); drag([(540,968),(540,760)],14,.1,1.4)
    r.cap('Stickers work the same way'); t(540,2210,1.4); t(794,1241,1.5); drag([(540,968),(150,740)],14,.1,1.4)
    r.cap('Shapes: rectangle, ellipse, star or arrow'); t(1004,2084,1); t(330,1970,.8); t(253,1860,.7); drag([(240,1090),(430,1230)],12,.1,1.4)
    r.cap('Save it with the check mark'); t(1006,2210,1.5); allow(); time.sleep(1.4); shot('raw/z_v7.png')
    r.cap('A page photographed at an angle? Open Crop and tap Corners'); back(1.4); t(X[0],Y[0],2); t(372,2175,1.6); t(727,1838,1.5)
    r.cap('Drag the four dots onto the corners of the page')
    for a,b in(((221,648),(339,781)),((859,648),(771,835)),((859,1499),(701,1307)),((221,1499),(395,1224))): drag([a,b],14,.15,.6)
    r.cap('Tap the check mark, and the page is straight'); shot('raw/z_v7b.png'); t(1006,2210,2.8); shot('raw/z_v7c.png'); done(r); sh('appops set com.imgedt.app MANAGE_MEDIA default')
globals()[sys.argv[1]]()
