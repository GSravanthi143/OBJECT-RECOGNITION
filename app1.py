import streamlit as st
from PIL import Image
import torch
import cv2
from ultralytics import YOLO

# Load pretrained YOLOv5 model
model = YOLO("yolov5s.pt")   # make sure yolov5s.pt is in the same folder as app1.py
model.predict(source=0, show=True)
# Run detection on an image
results = model("sample.jpg")   # replace "sample.jpg" with your test image file
results.show()

model_path = 'ultralytics/yolov5yolov5s.pt'
model = torch.load(model_path)['model'].float()

st.title("Objecmodel_path = r")
st.write("Upload an img or enable cam")

option = st.radio("Select Option", ["Image Upload", "Camera Feed"])

if option == "Image Upload":
    uploaded_file = st.file_uploader(
        "Upload an image file",
        type=["png", "jpg"]
    )
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption='Uploaded Image')
        if st.button("Detect Objects"):
            results = model(image)
            detected_image = results.render()[0]
            detected_image = Image.fromarray(detected_image)
            st.image(detected_image, caption="OutputImage")
elif option == "Camera Feed":
    run_camera = st.checkbox("Enable Camera")
    if run_camera:
        cam = cv2.VideoCapture(0)
        stframe = st.empty()
        while run_camera:
            ret, frame = cam.read()
            if not ret:
                st.error("Camera issue")
                break
            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )
            image = Image.fromarray(rgb_frame)
            results = model(image)
            detected_frame = results.render()[0]
            detected_frame = cv2.cvtColor(
                detected_frame,
                cv2.COLOR_RGB2BGR
            )
            stframe.image(detected_frame, channels="BGR")
        cam.release()
