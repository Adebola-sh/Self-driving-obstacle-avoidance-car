def convert_bbox_to_meters(bbox, image_width, image_height, scale_factor):
  """
  Converts bounding box coordinates from pixels to meters.


  Returns:
      Bounding box coordinates in meters (e.g., [xmin_meters, ymin_meters, xmax_meters, ymax_meters]).
  """

  xmin, ymin, xmax, ymax = bbox
  # Normalize bounding box coordinates (if necessary)
  if 0 <= xmin <= 1 and 0 <= xmax <= 1 and 0 <= ymin <= 1 and 0 <= ymax <= 1:
    xmin = xmin * image_width
    xmax = xmax * image_width
    ymin = ymin * image_height
    ymax = ymax * image_height

  # Convert to meters
  xmin_meters = xmin * scale_factor
  ymin_meters = ymin * scale_factor
  xmax_meters = xmax * scale_factor
  ymax_meters = ymax * scale_factor

  return [xmin_meters, ymin_meters, xmax_meters, ymax_meters]
