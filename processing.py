import cv2
import numpy as np

def calculate_area_percentage(mask, total_pixels):
    """Calculates the percentage of non-zero pixels in a mask."""
    # Count non-zero pixels in the mask
    area_pixels = cv2.countNonZero(mask)
    percentage = (area_pixels / total_pixels) * 100
    return percentage

def detect_vegetation(hsv_image, total_pixels):
    """
    Detects vegetation using green color thresholds in HSV space.
    Returns the mask, masked image, and percentage of vegetation.
    """
    # Define range for green color in HSV
    lower_green = np.array([30, 40, 40])
    upper_green = np.array([90, 255, 255])
    
    # Create mask
    mask = cv2.inRange(hsv_image, lower_green, upper_green)
    
    # Calculate percentage
    percentage = calculate_area_percentage(mask, total_pixels)
    
    return mask, percentage

def detect_water(hsv_image, total_pixels):
    """
    Detects water bodies using blue/dark thresholds in HSV space.
    Returns the mask, masked image, and percentage of water.
    """
    # Define range for blue/water color in HSV
    lower_blue = np.array([90, 40, 40])
    upper_blue = np.array([140, 255, 255])
    
    # Create mask
    mask = cv2.inRange(hsv_image, lower_blue, upper_blue)
    
    # Calculate percentage
    percentage = calculate_area_percentage(mask, total_pixels)
    
    return mask, percentage

def detect_urban(image, total_pixels):
    """
    Detects urban areas using edge detection and gray/brown color thresholds.
    Returns the mask, masked image, and percentage of urban area.
    """
    # Urban areas often have high texture (edges) and are gray/brown
    
    # 1. Edge detection for texture
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    
    # Dilate edges to fill gaps in urban structures
    kernel = np.ones((5,5), np.uint8)
    dilated_edges = cv2.dilate(edges, kernel, iterations=1)
    
    # 2. Color thresholding for gray/asphalt/concrete (in RGB space or HSV)
    # Using RGB here: Urban areas often have similar R, G, B values and low saturation
    hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    # Low saturation, varying value
    lower_gray = np.array([0, 0, 50])
    upper_gray = np.array([180, 50, 220])
    color_mask = cv2.inRange(hsv, lower_gray, upper_gray)
    
    # Combine edge mask and color mask (intersection or union depending on desired sensitivity)
    # Let's use bitwise OR to capture both dense textured areas and flat gray areas
    combined_mask = cv2.bitwise_or(dilated_edges, color_mask)
    
    # Calculate percentage
    percentage = calculate_area_percentage(combined_mask, total_pixels)
    
    return combined_mask, percentage

def apply_mask_color(image, mask, color):
    """
    Applies a color overlay to the original image based on the mask.
    color: tuple of (R, G, B) to overlay.
    """
    overlay = np.zeros_like(image, dtype=np.uint8)
    overlay[mask > 0] = color
    
    # Blend image and overlay
    alpha = 0.6
    result = cv2.addWeighted(overlay, alpha, image, 1 - alpha, 0)
    return result
