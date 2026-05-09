import os
import glob
for f in glob.glob('assets/*.png.png'):
    new_name = f.replace('.png.png', '.png')
    os.rename(f, new_name)
