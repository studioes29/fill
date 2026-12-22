from post import *
import sys
a=[cv2.resize(dev(f'p7/{i}.exr'),(540,675),interpolation=cv2.INTER_AREA) for i in (2,4,6,7)]
cv2.imwrite('/tmp/a.jpg',np.hstack(a))
