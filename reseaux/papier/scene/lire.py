from pap import *
import sys
def dev(f,out,expo):
    q=bpy.data.images.load(os.path.abspath(f));q.colorspace_settings.name='Non-Color';w,h=q.size;a=np.empty(w*h*4,'f4');q.pixels.foreach_get(a);im=a.reshape(h,w,4)[::-1,:,2::-1]*expo;print('papier',np.median(im[h//5:h//4,w//3:w//2],(0,1)))
    im=np.where(im>.86,.86+(1-np.exp(-(im-.86)/.14))*.14,im);s=np.where(im<=.0031308,im*12.92,1.055*np.power(np.maximum(im,1e-6),1/2.4)-.055);cv2.imwrite(out,(np.clip(cv2.resize(s.astype('f4'),(W,H),interpolation=cv2.INTER_AREA),0,1)*255).astype('u1'))
dev(sys.argv[1],sys.argv[2],float(sys.argv[3]))
