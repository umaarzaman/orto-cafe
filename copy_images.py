import os
import shutil

images_dir = "images"
if not os.path.exists(images_dir):
    os.makedirs(images_dir)

files_to_copy = {
    r"C:\Users\mcs\.gemini\antigravity\brain\2956267a-9f32-47df-bbe4-402e11a1b0b9\hero_cafe_interior_1775227503121.png": "hero_cafe.png",
    r"C:\Users\mcs\.gemini\antigravity\brain\2956267a-9f32-47df-bbe4-402e11a1b0b9\coffee_pour_1775227523247.png": "coffee_pour.png",
    r"C:\Users\mcs\.gemini\antigravity\brain\2956267a-9f32-47df-bbe4-402e11a1b0b9\avocado_toast_gourmet_1775227537173.png": "avocado_toast.png",
    r"C:\Users\mcs\.gemini\antigravity\brain\2956267a-9f32-47df-bbe4-402e11a1b0b9\premium_cheesecake_1775227552529.png": "cheesecake.png",
    r"C:\Users\mcs\.gemini\antigravity\brain\2956267a-9f32-47df-bbe4-402e11a1b0b9\cafe_gallery_interior_1775227571273.png": "gallery_interior.png"
}

for src, dest_name in files_to_copy.items():
    dest_path = os.path.join(images_dir, dest_name)
    shutil.copy2(src, dest_path)
    print(f"Copied to {dest_path}")
