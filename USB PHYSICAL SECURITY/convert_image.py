import base64
import os

# 1. Get the folder where THIS script is actually sitting
current_folder = os.path.dirname(os.path.abspath(__file__))

# 2. Build the full paths for the image and the output file
# Make sure your image is named 'logo_transparent.png'
image_filename = os.path.join(current_folder, "logo_transparent.png") 
output_filename = os.path.join(current_folder, "image_code.txt")

print(f"📂 Looking for image in: {image_filename}")

if not os.path.exists(image_filename):
    print(f"❌ Error: Could not find 'logo_transparent.png' in this folder.")
else:
    try:
        with open(image_filename, "rb") as image_file:
            b64_string = base64.b64encode(image_file.read()).decode('utf-8')
            
            # Write to the specific output path
            with open(output_filename, "w") as text_file:
                text_file.write(b64_string)
                
        print(f"✅ SUCCESS! File created at: {output_filename}")
        print("👉 Go to your Project folder, open 'image_code.txt', and copy the code.")
    except Exception as e:
        print(f"An error occurred: {e}")