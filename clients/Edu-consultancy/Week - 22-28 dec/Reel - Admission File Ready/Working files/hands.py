import subprocess, numpy as np, sys
from PIL import Image
FF="C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"   # any ffmpeg; run from Working files
def frames(p):
    raw=subprocess.run([FF,"-v","error","-i",p,"-vf","scale=180:320","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,320,180).astype(float)
pairs={"c2":(0,1),"c3":(1,2),"c4":(2,3),"c5":(3,4),"c6":(4,5),"c7":(5,5),"c8":(5,None)}
for c,(a,b) in pairs.items():
    F=frames(f"out/{c}.mp4")
    A=np.asarray(Image.open(f"stills/s{a}_720.png").convert("L").resize((180,320)),float)
    B=np.asarray(Image.open(f"stills/s{b}_720.png").convert("L").resize((180,320)),float) if b is not None else np.asarray(Image.open("first_frame_916.png").convert("L").resize((180,320)),float)
    dA=[np.abs(f-A).mean() for f in F]; dB=[np.abs(f-B).mean() for f in F]
    mot=[0]+[np.abs(F[i]-F[i-1]).mean() for i in range(1,len(F))]
    print(f"== {c} n={len(F)}")
    print(" t   dFirst dLast motion")
    for i in range(0,len(F),3):
        print(f" {i/24:4.2f} {dA[i]:5.1f} {dB[i]:5.1f} {mot[i]:5.2f}")
