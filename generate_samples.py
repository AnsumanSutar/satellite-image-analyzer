import os
import cv2
import numpy as np

def generate_samples():
    os.makedirs('sample_images', exist_ok=True)
    
    # 1. Simple farm with water (easy for thresholding)
    img1 = np.ones((500, 500, 3), dtype=np.uint8) * 100 # base gray (urban/bare land)
    # Add water (blue)
    cv2.circle(img1, (250, 250), 100, (150, 50, 0), -1) # BGR
    # Add vegetation (green)
    cv2.rectangle(img1, (50, 50), (150, 450), (50, 200, 50), -1)
    # Add urban (gray/texture)
    for _ in range(50):
        x, y = np.random.randint(300, 450, 2)
        cv2.rectangle(img1, (x, y), (x+20, y+20), (120, 120, 120), -1)
    cv2.imwrite('sample_images/synthetic_farm.jpg', img1)
    
    # 2. Mostly urban
    img2 = np.ones((500, 500, 3), dtype=np.uint8) * 120
    for _ in range(200):
        x, y = np.random.randint(0, 480, 2)
        w, h = np.random.randint(10, 40, 2)
        cv2.rectangle(img2, (x, y), (x+w, y+h), (80, 80, 80), -1)
    # small park
    cv2.circle(img2, (400, 100), 50, (30, 180, 30), -1)
    cv2.imwrite('sample_images/synthetic_urban.jpg', img2)
    
    # 3. Mostly water with islands
    img3 = np.ones((500, 500, 3), dtype=np.uint8) * 50
    img3[:, :, 0] = 180 # Mostly blue
    # Islands
    cv2.circle(img3, (150, 150), 80, (60, 160, 60), -1)
    cv2.circle(img3, (350, 350), 60, (50, 140, 50), -1)
    cv2.imwrite('sample_images/synthetic_islands.jpg', img3)
    
    print("Generated 3 synthetic sample images in 'sample_images/' directory.")

if __name__ == "__main__":
    generate_samples()
