import sys,subprocess,numpy as np,cv2
src,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
cap=cv2.VideoCapture(src); fps=cap.get(5); cap.set(cv2.CAP_PROP_POS_MSEC,a*1000)
ref=None
while True:
    t=cap.get(cv2.CAP_PROP_POS_MSEC)/1000; ok,f=cap.read()
    if not ok or t>b: break
    f=cv2.resize(f,(108,192)).astype(int)
    if ref is None: ref=f
    print(f'{t:.3f} mean={f.mean():.1f} std={f.std():.1f}')
