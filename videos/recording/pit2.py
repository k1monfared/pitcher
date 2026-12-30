from rec import *
def clean():
    preset(); go('loops & bookmarks')
    while find('delete',True): go('delete')
    sh('input keyevent 4'); time.sleep(.8)
    if find('+200c',True): hold('+200c'); go('remove')
    go('original')
    if not find('1x',True): drag([(768,1950),(768,1820)],14,.6)
    go('tuner')
    for i in (0,1):
        e=[n for n in nodes() if n[3]=='EditText'][i]
        if e[0]: t(*center(e),.8); sh('input keyevent 123; '+'input keyevent 67;'*8); sh('input keyevent 4'); time.sleep(.8)
    sh('input keyevent 4'); time.sleep(.8)
    print('speed',[q[0] for q in nodes() if q[0].endswith('x')])
if __name__=='__main__':
    clean()
    r=Rec('pitcher-2-features','pitcher','#8ab4ff'); r.start()
    r.cap('What key is it in? Open the tuner',1); t(346,1161,1.6)
    r.cap('Detect the note at the playhead. Here it is an A'); t(235,1812,2.6)
    r.cap('Type the note you want instead'); t(540,1995,1.4); typ('B4',1.4); sh('input keyevent 4'); time.sleep(1.4)
    r.cap('One tap applies the interval to the song'); swipe(540,1450,540,900,400,.8); t(540,2137,2)
    if find('Close sheet'): sh('input keyevent 4'); time.sleep(1)
    r.cap('Hold and drag above the wave to loop the part you practice'); drag([(420,1282),(720,1282)],22,.7,1.4)
    r.cap('Drag the speed control to slow it down. The pitch stays the same'); drag([(768,1820),(768,2090)],22,.6,1.4)
    r.cap('Press play and practice'); t(344,1811,4)
    r.stop(1); shot('raw/pitcher-2-shot.png'); print([q[0] for q in nodes() if q[0]][:14]); compose(r.name,'k1monfared.com/pitcher'); sheet(r.name)
