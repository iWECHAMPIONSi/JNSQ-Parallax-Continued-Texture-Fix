# JNSQ-Parallax-Continued-Texture-Fix

**You will need Python to run this**

This should work on Mac and Linux just fine

Copies the textures from JNSQ to JNSQ Parallax to fix it not finding textures

1. Go into the Python file using a text editor (or just Notepad works too)

2. Copy and paste the paths to JNSQ_Textures\PluginData and JNSQ_ParallaxScatters\Scaled\Textures (you'll need to make a Textures folder in the Scaled area) into their respective places in the code, (JNSQ goes into `jnsq_str`, Scaled\Textures goes into `textures_str`)

   2a. (optional, but if you are scared of code, then probably do this) If you don't feel confident or just simply want to make sure that if something is not right that you know about it in a controlled environment, just make a copy of JNSQ\JNSQ_Textures\PluginData somewhere and make a Textures folder somewhere (like Documents or Desktop), then use the paths to those instead (this is what I did)

   

4. Run the Python file

the end result should yield this: 

<img width="465" height="813" alt="image" src="https://github.com/user-attachments/assets/b1405e53-7b08-49cd-a2d5-a4ce63ccb47b" />

Congratulations, what could have taken hours of file copying and renaming took 2 seconds

If you did step 2a, then drag the Textures folder into JNSQ_ParallaxScatters\Scaled or its contents into JNSQ_ParallaxScatters\Scaled\Textures
