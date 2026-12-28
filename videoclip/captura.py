"""Captura de movimiento (esqueleto 3D del cuerpo y las manos) a partir del video de referencia."""
import sys,numpy as np,cv2,mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
vid,mod,out,a,b=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); M=vision.RunningMode.VIDEO
P=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=mod+'/pose.task'),running_mode=M,min_pose_detection_confidence=.6)); H=vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(base_options=BaseOptions(model_asset_path=mod+'/hand.task'),running_mode=M,num_hands=2))
c=cv2.VideoCapture(vid); f=c.get(5); c.set(1,round(a*f)); i=round(a*f); T=[];W=[];VI=[];I=[];HA=[]
while i<b*f:
    ok,im=c.read()
    if not ok: break
    im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(im,cv2.COLOR_BGR2RGB)); ms=int(i*1000/f); r=P.detect_for_video(im,ms); h=H.detect_for_video(im,ms); T.append(i/f)
    if r.pose_world_landmarks: q=r.pose_world_landmarks[0]; W.append([[l.x,l.y,l.z] for l in q]); VI.append([l.visibility for l in q]); I.append([[l.x,l.y] for l in r.pose_landmarks[0]])
    else: W.append(np.full((33,3),np.nan)); VI.append(np.zeros(33)); I.append(np.full((33,2),np.nan))
    x=np.full((2,21,3),np.nan)
    for l,hd in zip(h.hand_world_landmarks,h.handedness): x[0 if hd[0].category_name=='Left' else 1]=[[q.x,q.y,q.z] for q in l]
    HA.append(x); i+=1
np.savez(out,t=np.array(T),w=np.array(W,float),v=np.array(VI,float),i=np.array(I,float),h=np.array(HA)); print(out,len(T),'con cuerpo',int(np.isfinite(np.array(W,float)[:,0,0]).sum()))
