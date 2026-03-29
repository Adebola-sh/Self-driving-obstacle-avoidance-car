import time
from numpy import arcsin
from time import sleep

car_width = 1.5
focal_length = 1.5
pixel = 360
lane_width = 3
with open('data.txt', 'r') as f:
    data = f.read().splitlines()

# print(data)
# ids = [sub_data.split(",") for sub_data in data]
# print(ids)
# xs = [int(sub_data.split(',')[1]) for sub_data in data]
# print(xs)
# ys = [int(sub_data.split(',')[2]) for sub_data in data]
# print(ys)
# widths = [int(sub_data.split(',')[3]) for sub_data in data]


def get_destination(id_o, x, y, width, b, a= focal_length):
    # id /= pixel
    # x /= pixel
    # y /= pixel
    # width /= pixel
    if id_o > 0:
        r = (a**2 + b**2)**0.5
        if (x/1.5) > car_width:
        
            angle = 180- arcsin(b/r)
            direction = "left"
        else:
            angle = arcsin(b/r)
            direction = "right"

    return {"angle": angle, "direction":direction}


# for i in range(len(ids)):
#     id_o = ids[i]/pixel
#     width = widths[i]/pixel
#     x = xs[i]/pixel
#     y = ys[i]/pixel
#     output = get_destination(id_o, x, y, width, a=focal_length, b = car_width)
#     print(output)
#     sleep(1.2)

