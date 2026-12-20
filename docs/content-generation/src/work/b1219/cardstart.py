import sys,cv2,numpy as np
src=sys.argv[1]; start=float(sys.argv[2]) if len(sys.argv)>2 else 0
cap=cv2.VideoCapture(src); fps=cap.get(cv2.CAP_PROP_FPS); n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
i=0; prev=None
while True:
    ok,f=cap.read()
    if not ok: break
    t=i/fps
    if t>=start:
        m=f.reshape(-1,3).mean(0); sd=f.reshape(-1,3).std(0).mean()
        print(f'{t:6.3f} BGR={m.astype(int)} sd={sd:.1f}')
    i+=1
