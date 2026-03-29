import os
import re 
import cv2
import numpy as np
import time

videoPath = "current/test2.mp4"
video_capture = cv2.VideoCapture(videoPath)

while True:
    start = time.time()
    # read the video frame
    success, frame = video_capture.read()
    # in absence of any more frames to show, break out of the while loop
    if not success:
        break
    stencil = np.zeros_like(frame[:,:,0])
    polygon = np.array([[50,270], [220,160], [360,160], [480,270]]) # vertices shape of the region of interest (ROI) area 
    cv2.fillConvexPoly(stencil, polygon, 1)
    img = cv2.bitwise_and(frame[:,:,0], frame[:,:,0], mask=stencil)
    ret, thresh = cv2.threshold(img, 130, 145, cv2.THRESH_BINARY)
    lines = cv2.HoughLinesP(thresh, 1, np.pi/180, 30, maxLineGap=200)
    dmy = frame[:,:,0].copy()
    for line in lines:
        x1, y1, x2, y2 = line[0]
        cv2.line(dmy, (x1, y1), (x2, y2), (255, 0, 0), 3)
    

    masked = cv2.bitwise_and(frame[:,:,0], frame[:,:,0], mask=stencil)
  

    # apply Hough Line Transformation
    lines = cv2.HoughLinesP(thresh, 1, np.pi/180, 30, maxLineGap=200)
    dmy = frame.copy()
    for line in lines:
      x1, y1, x2, y2 = line[0]
      cv2.line(dmy, (x1, y1), (x2, y2), (255, 0, 0), 3)
      print("Detected line:", (x1, y1), (x2, y2))

    cv2.imshow('Lane Detection', dmy)
    if cv2.waitKey(1) &0xff == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()

