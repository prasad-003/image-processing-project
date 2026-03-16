# Image Quality Analyzer and Enhancement System

This project analyzes and improves image quality using computer vision techniques in Python.

## Features
- Blur detection using Laplacian operator
- Brightness analysis
- RGB color analysis
- Image quality score calculation
- Image quality grading
- Edge detection
- Histogram visualization
- Conditional image enhancement

## Technologies Used
- Python
- OpenCV
- NumPy
- Matplotlib
- Tkinter

## How the System Works

1. User selects an image from the system.
2. The program analyzes the image using image processing techniques.
3. The system calculates:
   - Blur Score
   - Brightness
   - RGB color distribution
4. An image quality score and grade are generated.
5. If the image is blurry or dark, the system enhances it automatically.
6. The system displays:
   - Input Image
   - Enhanced Image
   - Edge Detection
   - Histogram Graph

## Installation

Install required libraries:

```bash
pip install opencv-python numpy matplotlib
```

## How to Run

```bash
python analyzer.py
```

Then select an image when prompted.

## Output
The system displays:
- Input Image
- Enhanced Image
- Edge Detection
- Histogram Graph
- Image quality metrics in terminal

## Author
Prasad Achari
