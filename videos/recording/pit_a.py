from rec import *
preset(); go('loops & bookmarks')
while find('delete',True): go('delete')
sh('input keyevent 4'); time.sleep(1)
if find('+200c',True): hold('+200c'); go('remove')
if find('tap to keep'): go('original')
go('original'); 
while not find('1x',True): drag([(768,1820),(768,1840)],4,.3); print([q[0] for q in nodes() if q[0].endswith('x')]); break
drag([(300,1310),(640,1310)],10); go('loops & bookmarks'); print([q[0] for q in nodes() if q[0]]); 
while find('delete',True): go('delete')
sh('input keyevent 4')
