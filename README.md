# Simple Trichrome
A simple, easy-to-use GUI written in Python for the automatic registration and stacking of three image files corresponding to red, green, and blue color channels. Output images are known as trichromes and are frequently used to visualize multispectral image data in false color.

## UI Screenshot
<img width="1608" height="1266" alt="Screenshot 2026-06-21 214057" src="https://github.com/user-attachments/assets/2f83d9fc-9492-4274-b9be-e0ab2128e8bd" />

## Example Input Images and Trichrome
Blue channel (UV) image: <img width="5184" height="3456" alt="IMG_6219" src="https://github.com/user-attachments/assets/83f5e34c-99f9-4fe1-85ec-1cde0e61f086" />
Green channel (visible) image: <img width="5184" height="3456" alt="IMG_6220" src="https://github.com/user-attachments/assets/f08d5c3f-cf15-49c2-9e79-f2d9ecab0f20" />
Red channel (infrared) image: <img width="5184" height="3456" alt="IMG_6223" src="https://github.com/user-attachments/assets/cb41fa1e-fc5b-482b-aec8-3fbefb1ef986" />
Trichrome created with Simple Trichrome: <img width="5184" height="3456" alt="trichrome4" src="https://github.com/user-attachments/assets/c8e22296-dbad-4a7f-974e-22a9439f73a1" />

## Usage Instructions

### Installation and Dependencies
The .exe file for Windows x64 (Intel/AMD machines) published under Releases is a fully packaged turnkey application. No dependencies need to be installed.

To run the source code locally, the following libraries (modules) must be installed:
* numpy
* tkinter
* opencv-python
* matplotlib.pyplot
* Pillow

### Image Requirements
All three component images must depict the same scene and have the same dimensions. Component images should have the same file format, but this is not a hard requirement.

### Loading Images
Supported image formats are JPEG, PNG, TIFF, and BMP. Camera RAW files including CR3 and NEF are **NOT** supported.
Press on the "Select [COLOR] channel image" button to select a compatible image file from your computer. A preview will appear on screen.

### Configuring Settings
There are two settings to configure.
First is the alignment preset. This setting balances alignment accuracy and processing time, configuring the maximum number of image features the SIFT algorithm can detect. For data sets where the three component images are similar and/or contain high contrast and detail, choosing "Fast" may be appropriate. For more demanding applications, including alignment of ultraviolet (UV)
and infrared (IR) images, choosing "Accurate" may be necessary to obtain good results. "Standard" strikes a balance between "Fast" and "Accurate" for most applications. Processing may take several minutes for high-resolution images.
Next is choosing the reference image to which the other two images are aligned. The options are the red-channel, green-channel, or blue-channel images. For best alignment success rate and accuracy, it is recommended to prioritize reference images with greatest contrast and detail, and taken in the visible spectrum. 

### Generating and Saving Trichromes
Press "Align images and generate trichrome" once you have loaded three images and configured the settings. "Aligning images and generating trichrome" will show up on screen.
When the alignment and stacking process is complete, a preview of the trichrome will appear. Click "Save trichrome" to export the full-resolution trichrome.
If the alignment fails, choose a more accurate alignment preset and/or change which image you use as the alignment reference.
