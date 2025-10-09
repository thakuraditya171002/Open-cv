import cv2 

face_dedecter=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")

# img=cv2.imread("download.jpg")
# roi=face_dedecter.detectMultiScale(img,1.1,3)
# for x,y,h,w in roi:
#     cv2.rectangle(img,(x,y),(x+w,y+h),(23,420,20),3)
#     cv2.putText(img,f"Number of the Person {len(roi)}",(10,20), 1,1,(23,420,20),2)
# cv2.imshow("img",img)
# cv2.waitKey(0)

# vid=cv2.VideoCapture(0)
# while True:
#     is_true,frame=vid.read()
#     roi=face_dedecter.detectMultiScale(frame,1.1,3)
#     for x,y,h,w in roi:
#         cv2.rectangle(frame,(x,y),(x+w,y+h),(23,420,20),3)
#         cv2.putText(frame,f"Number of the Person {len(roi)}",(10,20), 1,1,(23,420,20),2)
#     cv2.imshow("frame",frame)
#     if cv2.waitKey(20) & 0xff==ord("x"):
#         break


        
