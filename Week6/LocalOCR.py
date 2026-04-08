# Azure Computer Vision - OCR from Local File
# Modern API v4.0+ using READ feature

from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
import os

# ============================================================
# CONFIGURATION
# ============================================================

ENDPOINT = ""
KEY = ""


# ============================================================
# Initialize Client
# ============================================================

client = ImageAnalysisClient(
    endpoint=ENDPOINT,
    credential=AzureKeyCredential(KEY)
)

# ============================================================
# OCR - READ FILE FROM LOCAL DISK
# ============================================================

print("="*80)
print("OCR: READ FILE - LOCAL IMAGE")
print("="*80)

# Path to local image (running from Learning folder)
# Learning/Week6/Handwritten_Notes/20240201_201437_1.jpg
local_image_path = os.path.join("Week6", "Handwritten_Notes", "20240201_201437_1.jpg")

print(f"\nExtracting text from: {local_image_path}\n")

try:
    # Read the local image file
    with open(local_image_path, "rb") as image_file:
        image_data = image_file.read()
    
    # Analyze image and extract text (synchronous - no polling!)
    result = client.analyze(
        image_data=image_data,
        visual_features=[VisualFeatures.READ],
        language="en"
    )
    
    # Print extracted text
    if result.read and len(result.read.blocks) > 0:
        print("EXTRACTED TEXT:")
        print("-"*80)
        
        # Iterate through text blocks
        for block_idx, block in enumerate(result.read.blocks, 1):
            print(f"\nText Block {block_idx}:")
            
            # Iterate through lines
            for line_idx, line in enumerate(block.lines, 1):
                print(f"  Line {line_idx}: {line.text}")
                print(f"  Bounding polygon: {line.bounding_polygon}")
                
                # Optional: Show individual words with confidence
                # Uncomment to see word-level details
                # for word in line.words:
                #     print(f"    Word: '{word.text}' (confidence: {word.confidence:.2%})")
        
        # Print all text together
        print("\n" + "="*80)
        print("FULL TEXT (Combined):")
        print("="*80)
        all_text = []
        for block in result.read.blocks:
            for line in block.lines:
                all_text.append(line.text)
        
        print("\n".join(all_text))
        
    else:
        print("No text detected in the image.")
        
except FileNotFoundError:
    print(f"❌ Error: File not found at '{local_image_path}'")
    print(f"\nMake sure:")
    print(f"  1. You're running this from the 'Learning' folder")
    print(f"  2. The path 'Week6/Handwritten_Notes/20240201_201437_1.jpg' exists")
    print(f"  3. The image file is in the correct location")
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*80)
print("OCR Complete!")
print("="*80)