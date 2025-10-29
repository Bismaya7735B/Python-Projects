import cv2
import numpy as np
import matplotlib.pyplot as plt
black = np.zeros((100, 100), dtype=np.uint8)
white=np.ones((10,10),dtype=np.uint8)

black[0:10,0:10]=white
black[10:20,10:20]=white

sq=black[0:20,0:20]
chess=np.tile(sq,(4,4))
plt.xticks([])
plt.yticks([])
plt.imshow(chess,cmap='gray')
plt.show()