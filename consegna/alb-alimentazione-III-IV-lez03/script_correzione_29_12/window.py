import subprocess,sys,numpy as np
from PIL import Image
W,H=1920,1080; FS=W*H*3
def frames_in(src,t0,n):
    p=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-ss',f'{t0+1/60:.5f}','-i',src,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    return p
def encoder(out):
    return subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-bsf:v','h264_metadata=aud=insert','-f','h264',out],stdin=subprocess.PIPE)
def run(src,t0,n,out,fn):
    d=frames_in(src,t0,n); e=encoder(out)
    for i in range(n):
        b=d.stdout.read(FS)
        assert len(b)==FS,(i,len(b))
        a=np.frombuffer(b,np.uint8).reshape(H,W,3)
        r=fn(i,a)
        e.stdin.write((a if r is None else r).tobytes())
    e.stdin.close(); e.wait(); d.stdout.close(); d.wait()
