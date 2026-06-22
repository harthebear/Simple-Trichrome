# -*- coding: utf-8 -*-
"""
Created on Tue Jun  2 15:28:13 2026

@author: harri
"""
#IMAGE DISPLAY PROPER CENTERING MATH

import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog as fd
from tkinter.messagebox import showinfo, showerror
import matplotlib.pyplot as plt

root = tk.Tk(baseName = "Simple Trichrome")
root.geometry("800x600")
root.title("Simple Trichrome")
root.resizable(False, False)
label1 = tk.Label(root, text = "Simple", fg = "red", font = ("Arial", 20))
label1.place(x = 10, y = 10)
label2 = tk.Label(root, text = "Tri", fg = "green", font = ("Arial", 20))
label2.place(x = 102, y = 10)
label3 = tk.Label(root, text = "chrome", fg = "blue", font = ("Arial", 20))
label3.place(x = 135, y = 10)
fileTypeLabel = tk.Label(root, text = "Supported image formats: JPG, JPEG, PNG, TIF, TIFF, BMP. RAW image formats not supported.", font = ("Arial", 10))
fileTypeLabel.place(x = 10, y = 45)

trichromeDisplayLabel = tk.Label(root)
redImageDisplayLabel = tk.Label(root)
greenImageDisplayLabel = tk.Label(root)
blueImageDisplayLabel = tk.Label(root)
redNameDisplayLabel = tk.Label(root)
redNameDisplayLabel.config(font = ("Arial", 10))
greenNameDisplayLabel = tk.Label(root)
greenNameDisplayLabel.config(font = ("Arial", 10))
blueNameDisplayLabel = tk.Label(root)
blueNameDisplayLabel.config(font = ("Arial", 10))


img1Color = None
img2Color = None
img3Color = None

img1Display = None
img2Display = None
img3Display = None

trichrome = np.zeros(1)

alignTo = "NONE"
alignToOptions = ["RED channel reference image", "GREEN channel reference image", "BLUE channel reference image"]
alignmentPreset = "NONE"
alignmentPresetOptions = ["Fast (recommended for similar-looking channel images)", "Standard", "Accurate (slower, recommended for landscapes or UV-VIS-NIR trichromes)"]

currentDirectory = os.path.dirname(os.path.abspath(sys.argv[0]))

fileTypes = (
    ("JPEG", ".jpeg"),
    ("JPG", ".jpg"),
    ("PNG", ".png"),
    ("TIF", ".tif"),
    ("TIFF", ".tiff"),
    ("BMP", ".bmp")
    )

def chooseRedFile():
    redFileName = fd.askopenfilename(title = "Select RED channel image", initialdir = currentDirectory, filetypes = fileTypes)
    if redFileName == "":
        showerror(title = "Error", message = "Please select a file.")
        return
    else:
        try:
            global img1Color
            global img2Color
            global img3Color
            
            img1Color = cv2.imread(redFileName)
            img1Temp = Image.open(redFileName)
            redImageDisplayLabel.place_forget()
            redNameDisplayLabel.place_forget()
            img1Size = img1Temp.size
            factor = img1Size[0] / 160
            if (img1Size[1] / factor) > 300: # tall and skinny image
                factor = img1Size[1] / 120
            displayHeight = int(img1Size[1] / factor)
            displayWidth = int(img1Size[0] / factor)
            img1Display = img1Temp.resize((displayWidth, displayHeight))
            displayImg = ImageTk.PhotoImage(img1Display)
            redImageDisplayLabel.config(image = displayImg)
            redImageDisplayLabel.image = displayImg
            #place position = center - half of image dimensions
            redImageDisplayLabel.place(x = int(135 - (displayWidth / 2)), y = int(130 - (displayHeight / 2)))
            if len(redFileName) > 30:
                index = len(redFileName) - 27
                if len(redFileName) - 27 < 0:
                    index = 0
                redFileName = "..." + redFileName[index:]
            redNameDisplayLabel.config(text = redFileName)
            redNameDisplayLabel.place(x = 55, y = 199)
            if ((img1Color is not None) and (img2Color is not None) and (img3Color is not None)) and ((len(img1Color) == len(img2Color) and len(img2Color) == len(img3Color) and len(img1Color) == len(img3Color) and len(img1Color[0]) == len(img2Color[0]) and len(img2Color[0]) == len(img3Color[0]) and len(img1Color[0]) == len(img3Color[0]))):
                generateButton.config(state = tk.NORMAL)
            elif ((img1Color is not None) and (img2Color is not None) and (img3Color is not None)) and not ((len(img1Color) == len(img2Color) and len(img2Color) == len(img3Color) and len(img1Color) == len(img3Color) and len(img1Color[0]) == len(img2Color[0]) and len(img2Color[0]) == len(img3Color[0]) and len(img1Color[0]) == len(img3Color[0]))):
                showerror(title = "Error", message = "The dimensions of the three color channel images must match.")
                generateButton.config(state = tk.DISABLED)
            else:
                generateButton.config(state = tk.DISABLED)
        except Exception as ex:
            showerror(title = "Exception occurred", message = ex)
    
    
def chooseGreenFile():
    greenFileName = fd.askopenfilename(title = "Select GREEN channel image", initialdir = currentDirectory, filetypes = fileTypes)
    if greenFileName == "":
        showerror(title = "Error", message = "Please select a file.")
        return
    else:
        try:
            global img1Color
            global img2Color
            global img3Color
            img2Color = cv2.imread(greenFileName)
            img2Temp = Image.open(greenFileName)
            greenImageDisplayLabel.place_forget()
            greenNameDisplayLabel.place_forget()
            img2Size = img2Temp.size
            factor = img2Size[0] / 160
            if (img2Size[1] / factor) > 300: # tall and skinny image
                factor = img2Size[1] / 120
            displayHeight = int(img2Size[1] / factor)
            displayWidth = int(img2Size[0] / factor)
            img2Display = img2Temp.resize((displayWidth, displayHeight))
            displayImg = ImageTk.PhotoImage(img2Display)
            greenImageDisplayLabel.config(image = displayImg)
            greenImageDisplayLabel.image = displayImg
            #place position = center - half of image dimensions
            greenImageDisplayLabel.place(x = int(390 - (displayWidth / 2)), y = int(130 - (displayHeight / 2)))
            if len(greenFileName) > 30:
                index = len(greenFileName) - 27
                if len(greenFileName) - 27 < 0:
                    index = 0
                greenFileName = "..." + greenFileName[index:]
            greenNameDisplayLabel.config(text = greenFileName)
            greenNameDisplayLabel.place(x = 318, y = 199)
            if ((img1Color is not None) and (img2Color is not None) and (img3Color is not None)) and ((len(img1Color) == len(img2Color) and len(img2Color) == len(img3Color) and len(img1Color) == len(img3Color) and len(img1Color[0]) == len(img2Color[0]) and len(img2Color[0]) == len(img3Color[0]) and len(img1Color[0]) == len(img3Color[0]))):
                generateButton.config(state = tk.NORMAL)
            elif ((img1Color is not None) and (img2Color is not None) and (img3Color is not None)) and not ((len(img1Color) == len(img2Color) and len(img2Color) == len(img3Color) and len(img1Color) == len(img3Color) and len(img1Color[0]) == len(img2Color[0]) and len(img2Color[0]) == len(img3Color[0]) and len(img1Color[0]) == len(img3Color[0]))):
                showerror(title = "Error", message = "The dimensions of the three color channel images must match.")
                generateButton.config(state = tk.DISABLED)
            else:
                generateButton.config(state = tk.DISABLED)
        except Exception as ex:
            showerror(title = "Exception occurred", message = ex)
    
def chooseBlueFile():
    blueFileName = fd.askopenfilename(title = "Select BLUE channel image", initialdir = currentDirectory, filetypes = fileTypes)
    if blueFileName == "":
        showerror(title = "Error", message = "Please select a file.")
        return
    else:
        try:
            global img1Color
            global img2Color
            global img3Color
            img3Color = cv2.imread(blueFileName)
            img3Temp = Image.open(blueFileName)
            blueImageDisplayLabel.place_forget()
            blueNameDisplayLabel.place_forget()
            img3Size = img3Temp.size
            factor = img3Size[0] / 160
            if (img3Size[1] / factor) > 300: # tall and skinny image
                factor = img3Size[1] / 120
            displayHeight = int(img3Size[1] / factor)
            displayWidth = int(img3Size[0] / factor)
            img3Display = img3Temp.resize((displayWidth, displayHeight))
            displayImg = ImageTk.PhotoImage(img3Display)
            blueImageDisplayLabel.config(image = displayImg)
            blueImageDisplayLabel.image = displayImg
            #place position = center - half of image dimensions
            blueImageDisplayLabel.place(x = int(645 - (displayWidth / 2)), y = int(130 - (displayHeight / 2)))
            if len(blueFileName) > 30:
                index = len(blueFileName) - 27
                if len(blueFileName) - 27 < 0:
                    index = 0
                blueFileName = "..." + blueFileName[index:]
            fileNameDisplayLabel2 = tk.Label(root, text = blueFileName, font = ("Arial", 10))
            fileNameDisplayLabel2.place(x = 560, y = 199)
            if ((img1Color is not None) and (img2Color is not None) and (img3Color is not None)) and ((len(img1Color) == len(img2Color) and len(img2Color) == len(img3Color) and len(img1Color) == len(img3Color) and len(img1Color[0]) == len(img2Color[0]) and len(img2Color[0]) == len(img3Color[0]) and len(img1Color[0]) == len(img3Color[0]))):
                generateButton.config(state = tk.NORMAL)
            elif ((img1Color is not None) and (img2Color is not None) and (img3Color is not None)) and not ((len(img1Color) == len(img2Color) and len(img2Color) == len(img3Color) and len(img1Color) == len(img3Color) and len(img1Color[0]) == len(img2Color[0]) and len(img2Color[0]) == len(img3Color[0]) and len(img1Color[0]) == len(img3Color[0]))):
                showerror(title = "Error", message = "The dimensions of the three color channel images must match.")
                generateButton.config(state = tk.DISABLED)
            else:
                generateButton.config(state = tk.DISABLED)
        except Exception as ex:
            showerror(title = "Exception occurred", message = ex)
            
def generateTrichrome():
    global img1Color
    global img2Color
    global img3Color
    global trichrome
    alignToLocal = alignToDropdown.get()
    alignPresetLocal = alignPresetDropdown.get()
    numFeatures = 0
    numTrees = 0
    numChecks = 0
    try:
        img1Mono = cv2.cvtColor(img1Color, cv2.COLOR_BGR2GRAY)
        img2Mono = cv2.cvtColor(img2Color, cv2.COLOR_BGR2GRAY)
        img3Mono = cv2.cvtColor(img3Color, cv2.COLOR_BGR2GRAY)
        imgsMono = [img1Mono, img2Mono, img3Mono]
    except Exception as ex:
        showerror(title = "Error", message = ex)
        return
    referenceIndex = -1
    align1Index = -1
    align2Index = -1
    if alignToLocal == "RED channel reference image":
        referenceIndex = 0 #red channel
        align1Index = 1 #green channel
        align2Index = 2 #blue channel
    elif alignToLocal == "GREEN channel reference image":
        referenceIndex = 1 #green channel
        align1Index = 0 #red channel
        align2Index = 2 #blue channel
    elif alignToLocal == "BLUE channel reference image":
        referenceIndex = 2 #blue channel
        align1Index = 0 #red channel
        align2Index = 1 #green channel
    else:
        showerror(title = "Error", message = "Please select a valid reference channel image.")
        return
    if alignPresetLocal == "Fast (recommended for similar-looking channel images)":
        numFeatures = 3000
        numTrees = 5
        numChecks = 20
    elif alignPresetLocal == "Standard":
        numFeatures = 10000
        numTrees = 5
        numChecks = 35
    elif alignPresetLocal == "Accurate (slower, recommended for landscapes or UV-VIS-NIR trichromes)":
        numFeatures = 20000
        numTrees = 5
        numChecks = 50
    elif alignPresetLocal == "hidden":
        showerror(title = "unimplemented", message = "unimplemented")
    else:
        showerror(title = "Error", message = "Please select a valid alignment preset")
        return
    
    height, width = imgsMono[0].shape

    #find keypoints and descriptors for each image
    detector = cv2.SIFT_create(nfeatures=numFeatures)
    keypt1, desc1 = detector.detectAndCompute(imgsMono[0], None) #compute for red channel
    #alignmentProgressLabel.config(text = "Found keypoints for red channel image.")
    keypt2, desc2, = detector.detectAndCompute(imgsMono[1], None) #compute for green channel
    #alignmentProgressLabel.config(text = "Found keypoints for green channel image.")
    keypt3, desc3 = detector.detectAndCompute(imgsMono[2], None) #compute for blue channel
    #alignmentProgressLabel.config(text = "Found keypoints for blue channel image.")
    
    keypoints = [keypt1, keypt2, keypt3]
    descriptors = [desc1, desc2, desc3]
    
    #find matches between descriptors in two images
    indexParams = dict(algorithm = 0, trees = numTrees)
    searchParams = dict(checks=numChecks) 
    matcher = cv2.FlannBasedMatcher(indexParams,searchParams)
    
    matches1 = matcher.knnMatch(descriptors[align1Index], descriptors[referenceIndex], k = 2)
    #alignmentProgressLabel.config(text = "First descriptor matching complete.")
    matches2 = matcher.knnMatch(descriptors[align2Index], descriptors[referenceIndex], k = 2)
    #alignmentProgressLabel.config(text = "Second descriptor matching complete.")
    
    goodMatches1 = []
    for i, (m, n) in enumerate(matches1):
        if (m.distance < 0.75 * n.distance):
            goodMatches1.append((m, n))
            
    #print("A")
            
    goodMatches2 = []
    for i, (m, n) in enumerate(matches2):
        if (m.distance < 0.75 * n.distance):
            goodMatches2.append((m, n))
            
    #print("B")
            
    mtrx_A1 = np.zeros((len(goodMatches1), 2))
    mtrx_A2 = np.zeros((len(goodMatches1), 2))

    mtrx_B1 = np.zeros((len(goodMatches2), 2))
    mtrx_B2 = np.zeros((len(goodMatches2), 2))
    
    #print("C")
    
    for i in range(len(goodMatches1)):
        m, n = goodMatches1[i]
        mtrx_A1[i, :] = keypoints[align1Index][m.queryIdx].pt
        mtrx_A2[i, :] = keypoints[referenceIndex][m.trainIdx].pt
        
    #print("D")
        
    for i in range(len(goodMatches2)):
        m, n = goodMatches2[i]
        mtrx_B1[i, :] = keypoints[align2Index][m.queryIdx].pt
        mtrx_B2[i, :] = keypoints[referenceIndex][m.trainIdx].pt
        
    #print("E")
        
    homography1, notUsed = cv2.findHomography(mtrx_A1, mtrx_A2, cv2.RANSAC)
    homography2, notUsed = cv2.findHomography(mtrx_B1, mtrx_B2, cv2.RANSAC)
    #print("F")
    newImg1 = cv2.warpPerspective(imgsMono[align1Index], homography1, (width, height))
    newImg2 = cv2.warpPerspective(imgsMono[align2Index], homography2, (width, height))
    #print("G")
    if alignToLocal == "RED channel reference image":
        finalChannels = [imgsMono[0], newImg1, newImg2]
    elif alignToLocal == "GREEN channel reference image":
        finalChannels = [newImg1, imgsMono[1], newImg2]
    elif alignToLocal == "BLUE channel reference image":
        finalChannels= [newImg1, newImg2, imgsMono[2]]
        
    trichrome = np.dstack(finalChannels)
    
def trichromeGeneratorHandler():
    generateButton.config(state = tk.DISABLED)
    generateButton.update_idletasks()
    saveButton.config(state = tk.DISABLED)
    saveButton.update_idletasks()
    trichromeDisplayLabel.place_forget()
    trichromeDisplayLabel.update_idletasks()
    alignmentProgressLabel = tk.Label(text = ".", font = ("Arial", 12))
    alignmentProgressLabel.place(x = 145, y = 430)
    alignmentProgressLabel.config(text = "Aligning images and generating trichrome.")
    alignmentProgressLabel.update_idletasks()
    trichromeExists = False
    try:
        generateTrichrome()
    except Exception as ex:
        showerror(title = "Error occured during alignment.", message = "Make sure that images are not mistmatched. " + ex)
        if trichromeExists:
            saveButton.config(state = tk.NORMAL)
        generateButton.config(state = tk.NORMAL)
        return
    alignmentProgressLabel.place_forget()
    alignmentProgressLabel.update_idletasks()
    try:
        height, width, channels = trichrome.shape
        factor = width / 500
        if (height / factor) > 300: # tall and skinny image
            factor = height / 300
        displayHeight = int(height / factor)
        displayWidth = int(width / factor)
        displayImg = Image.fromarray(trichrome).resize((displayWidth, displayHeight))
        labelImg = ImageTk.PhotoImage(displayImg)
        trichromeDisplayLabel.config(image = labelImg)
        trichromeDisplayLabel.image = labelImg
        trichromeDisplayLabel.place(x = int(300 - (displayWidth / 2)), y = int(425 - (displayHeight / 2)))
        trichromeExists = True
    except Exception as ex:
        generateButton.config(state = tk.NORMAL)
        if trichromeExists:
            saveButton.config(state = tk.NORMAL)

    if trichromeExists:
        saveButton.config(state = tk.NORMAL)
    generateButton.config(state = tk.NORMAL)
    
def saveTrichrome():
    trichromeSave = Image.fromarray(trichrome)
    saveFileName = fd.asksaveasfilename(title = "Save trichrome", defaultextension = ".png", filetypes = fileTypes)
    try:
        print(saveFileName)
        trichromeSave.save(saveFileName)
    except Exception as ex:
        showerror(title = "Error occured while saving.", message = ex)
    
xInterval = 250
startX = 65
redButton = ttk.Button(root, text = "Select RED channel image", command = chooseRedFile)
redButton.place(x = startX, y = 220)

greenButton = ttk.Button(root, text = "Select GREEN channel image", command = chooseGreenFile)
greenButton.place(x = startX + xInterval, y = 220)

blueButton = ttk.Button(root, text = "Select BLUE channel image", command = chooseBlueFile)
blueButton.place(x = startX + (2 * xInterval) + 5, y = 220)

generateButton = ttk.Button(root, text = "Align images and generate trichrome", command = trichromeGeneratorHandler)
generateButton.config(state = tk.DISABLED)
generateButton.place(x = 550, y = 490)

saveButton = ttk.Button(root, text = "Save trichrome", command = saveTrichrome)
saveButton.config(state = tk.DISABLED)
saveButton.place(x = 550, y = 560)

alignToDropdown = ttk.Combobox(root, values = alignToOptions)
alignToDropdown.set("Align images to...")
alignToDropdown.config(width = 32)
alignToDropdown.place(x = 550, y = 415)

alignPresetDropdown = ttk.Combobox(root, values = alignmentPresetOptions)
alignPresetDropdown.set("Choose alignment preset")
alignPresetDropdown.config(width = 32)
alignPresetDropdown.place(x = 550, y = 340)
        
root.mainloop()
