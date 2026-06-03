from gradcam import save_gradcam

img_path = "data/processed/test/RP/Retinitis Pigmentosa3.jpg"
model_path = "classifier/inception_rp.h5"
output_path = "explainability/output/gradcam_result.png"

save_gradcam(img_path, model_path, output_path)
print("Grad-CAM saved at:", output_path)
