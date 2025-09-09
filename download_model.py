import urllib.request

url = "https://github.com/ultralytics/yolov5/releases/download/v6.0/yolov5s.pt"
urllib.request.urlretrieve(url, "yolov5s.pt")

print("Download completed: yolov5s.pt")
