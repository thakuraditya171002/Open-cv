import cv2

# img=cv2.imread("OURCE6628.JPG")
# cv2.imshow("img",img)
# blur=cv2.GaussianBlur(img,(11,11),10)
# cv2.imshow("blur",blur)
# edges=cv2.Canny(blur,100,100)
# cv2.imshow("edges",edges)
# color=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
# cv2.imshow("color",color)
# cv2.waitKey(0)

cap=cv2.VideoCapture(0)
while True:
    is_true,frame=cap.read()
    cv2.imshow("frame",frame)
    blur=cv2.GaussianBlur(frame,(11,11),10)
    cv2.imshow("blur",blur)
    edges=cv2.Canny(frame,100,100)
    cv2.imshow("edges",edges)
    color=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    cv2.imshow("color",color)
    if cv2.waitKey(20) & 0xff==ord("x"):
        break 