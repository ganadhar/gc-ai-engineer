# Azure Computer Vision - OCR (Text Extraction)
# Modern API v4.0+ using READ feature

from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential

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
# OCR - READ FILE FROM URL
# ============================================================

print("="*80)
print("OCR: READ FILE - REMOTE IMAGE")
print("="*80)

# Image with text
read_image_url = "https://learn.microsoft.com/azure/ai-services/computer-vision/media/quickstarts/presentation.png"

print(f"\nExtracting text from: {read_image_url}\n")

try:
    # Analyze image and extract text (synchronous - no polling needed!)
    result = client.analyze_from_url(
        image_url=read_image_url,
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
                print(f"  Bounding box: {line.bounding_polygon}")
                
                # Optional: Show individual words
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
        
except Exception as e:
    print(f"Error: {e}")

print("\n" + "="*80)
print("OCR Complete!")
print("="*80)