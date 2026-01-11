import imageio.v3 as iio
filenames=['cindy1.png','cindy2.png']
images=[]

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('cindy.gif', images, duration = 500, loop = 0)