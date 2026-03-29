from "perception_code" import obstacle_detection
from .plan import get_destination
from time import sleep

car_width = 1.5
focal_length = 1.5
pixel = 360
lane_width = 3

while True:
    data = obstacle_detection()
    id = data[0]/pixel
    width = data[1]/pixel
    x = data[2]/pixel
    y = data[3]/pixel
    output = get_destination(id, x, y, width, a=focal_length, b = car_width)
    sleep(1.2)
