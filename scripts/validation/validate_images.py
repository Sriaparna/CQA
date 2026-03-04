import os

def validate_images(folder):
    files = os.listdir(folder)
    assert len(files) > 0, "No images found"
    for f in files:
        assert f.lower().endswith((".png", ".jpg", ".jpeg")), f"Invalid file type: {f}"
    print("Image validation passed.")