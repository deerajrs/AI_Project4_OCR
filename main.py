import cv2
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# If Tesseract is not detected automatically, uncomment the next line
# and make sure the path matches your installation.
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
image = cv2.imread("sample.jpg")

# Check if image exists
if image is None:
    print("Error: sample.jpg not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Extract text
text = pytesseract.image_to_string(gray)

# Display extracted text
print("Extracted Text:")
print("----------------")
print(text)

# Save extracted text into a file
with open("output.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("\nText has been saved to output.txt")