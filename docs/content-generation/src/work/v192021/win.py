import cv2,sys
cap=cv2.VideoCapture(sys.argv[1]);fps=cap.get(5);i=0;on=None
while True:
    ok,f=cap.read()
    if not ok:break
    r=f[1180:1290,700:880]; m=r.mean(); s=r.std()
    b= m>185
    if b!=on: print(round(i/fps,2),b,round(m)); on=b
    i+=1
