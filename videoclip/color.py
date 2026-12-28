"""Etalonaje: resplandor (bloom), halacion, equilibrio de color, vineta y grano."""
import sys,numpy as np; from scipy.ndimage import gaussian_filter as G; from skimage.io import imread,imsave
def grade(im,seed=0,bal=(1.0,1.0,1.0)):
    x=(im[...,:3]/255.)**2.2; h,w=x.shape[:2]; m=x.max(-1,keepdims=True); hi=x*np.clip((m-.45)/.5,0,1)**1.5; b=0
    for s,k in((w/400,.35),(w/110,.28),(w/32,.22)): b=b+k*np.stack([G(hi[...,c],s) for c in range(3)],-1)
    x=x+b*np.array((1.05,.97,.95)); L=(x@[.2126,.7152,.0722])[...,None]; t=np.clip(L/.55,0,1); x=x*((1-t)*np.array((.84,1.0,1.13))+t*np.array((1.06,1.0,.90)))*np.array(bal)
    x=L+(x-L)*1.10; x=np.clip(x,0,None)**(1/2.2); x=np.where(x>.8,.8+.2*np.tanh((x-.8)/.2),x); x=x+.06*(x-.5)*(1-np.abs(2*np.clip(x,0,1)-1))
    Y,X=np.mgrid[-1:1:h*1j,-1:1:w*1j]; x*=(1-.26*np.clip((X**2+Y**2)/2,0,1)**1.4)[...,None]; x+=np.random.default_rng(seed).normal(size=(h,w,1))*.012
    return (np.clip(x,0,1)*255).round().astype(np.uint8)
if __name__=='__main__':
    for f in sys.argv[2:]: imsave(sys.argv[1]+'/'+f.split('/')[-1],grade(imread(f)),check_contrast=False)
