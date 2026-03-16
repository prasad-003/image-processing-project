import cv2
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# -------- SELECT IMAGE --------
Tk().withdraw()
file_path = askopenfilename(title="Select an Image")

if not file_path:
    print("No image selected")
    exit()

image = cv2.imread(file_path)

if image is None:
    print("Error reading image")
    exit()

original = image.copy()

# -------- GRAYSCALE --------
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# -------- BLUR DETECTION --------
blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()
print("\nBlur Score:", blur_score)

# -------- BRIGHTNESS --------
brightness = np.mean(gray)
print("Brightness:", brightness)

# -------- RGB ANALYSIS --------
b,g,r = cv2.split(image)

print("Average Red:", np.mean(r))
print("Average Green:", np.mean(g))
print("Average Blue:", np.mean(b))

# -------- CONDITIONAL PROCESSING --------
processed = image.copy()

if blur_score < 100:
    print("Image is blurry → applying sharpening")

    kernel = np.array([[0,-1,0],
                       [-1,5,-1],
                       [0,-1,0]])

    processed = cv2.filter2D(processed,-1,kernel)

if brightness < 80:
    print("Image is dark → increasing brightness")

    processed = cv2.convertScaleAbs(processed,alpha=1.2,beta=40)

enhanced = processed

# -------- EDGE DETECTION --------
blur = cv2.GaussianBlur(gray,(5,5),0)
edges = cv2.Canny(blur,50,150)

# -------- IMAGE QUALITY SCORE --------
quality_score = min(100,int((blur_score/15)+brightness/2))
print("\nImage Quality Score:",quality_score,"/100")

# -------- IMAGE QUALITY GRADE --------
if quality_score >= 90:
    grade = "Excellent"
elif quality_score >= 70:
    grade = "Good"
elif quality_score >= 50:
    grade = "Average"
else:
    grade = "Poor"

print("Image Quality Grade:",grade)

# -------- SUGGESTIONS --------
print("\nSuggestions:")

if blur_score < 100:
    print("- Increase sharpness")

if brightness < 80:
    print("- Increase brightness")

if brightness > 180:
    print("- Reduce brightness")

if blur_score >= 100 and 80 <= brightness <= 180:
    print("- Image quality is good")

# -------- HISTOGRAM --------
if blur_score < 100:
    color = "red"
    title = "Blurry Image Histogram"
else:
    color = "green"
    title = "Sharp Image Histogram"

plt.figure()
plt.hist(gray.ravel(),256,[0,256],color=color)
plt.title(title)
plt.xlabel("Pixel Value")
plt.ylabel("Frequency")

# Show graph without blocking
plt.show(block=False)
plt.pause(0.001)

# -------- LABEL IMAGES --------
cv2.putText(original,"INPUT IMAGE",(20,30),
            cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,255,255),2)

cv2.putText(enhanced,"ENHANCED IMAGE",(20,30),
            cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,255,255),2)

# -------- DISPLAY WINDOWS --------
cv2.imshow("Input Image",original)
cv2.imshow("Enhanced Image",enhanced)
cv2.imshow("Edge Detection",edges)

cv2.waitKey(0)
cv2.destroyAllWindows()