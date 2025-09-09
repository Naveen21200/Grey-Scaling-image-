import cv2  #importing computer vision for visualising

img=cv2.imread("E:\AI PROGRAMS\cat.png.webp")   #read the image

greyimg=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)    #Change it to grey scaled image 

cv2.imshow("original",img)      #Print original image

cv2.imshow("greyscaled",greyimg)  #Print grey scaled image

cv2.imwrite("cat.png",greyimg)   #Saves the image

print(img.shape)

print(greyimg.shape)

