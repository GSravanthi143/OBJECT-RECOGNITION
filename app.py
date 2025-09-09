import streamlit as st
from PIL import Image
import torch
import cv2

model = torch.hub.load('ultralytics/yolov5', 'yolov5s', force_reload=True)

st.title("Object Detection")
st.write("Upload an image or enable the camera")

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
            st.image(detected_image, caption="Output Image")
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