**[watch the demo (1:56)](https://github.com/user-attachments/assets/7f19631e-5425-4243-9b06-270013b62476)** · [download MP4](https://github.com/Roham-s06/PhotoFilterLab/raw/refs/heads/main/demo.mp4)

https://github.com/user-attachments/assets/7f19631e-5425-4243-9b06-270013b62476

# Photo Filter Lab

CISC 121 · Queen’s University · [oЯ]hAM SaLEh

for homework 2,  i had to type in three numbers for brightness,  contrast and colour.  at some point i used 1.8 for brightness.  now, if you asked me how bright i wanted a photo to be,  how would i know the answer was 1.8 before seeing it?

that’s pretty much why i wanted to make this.  you can upload your own photo,  move a slider and see what that number actually does to it.

## how to run it

i used Python 3.9.6,  Streamlit 1.50.0 and Pillow 11.3.0.  download the repository,  unzip it and open a terminal in the folder containing `main.py`.

```bash
python3 -m pip install streamlit==1.50.0 Pillow==11.3.0
python3 -m streamlit run main.py
```

on Windows,  use `py` in place of `python3`.  if the browser doesn’t open automatically,  open the local URL printed in the terminal.

## try it with a photo

choose a JPG or PNG with a bright sky and something in the shade.  bring **Brightness** up to +50 and look at the sky.  now put it back to 0,  bring **Shadows** up to +50 and look at the same spot.  the two sliders have the same value,  so why does the sky look different?

**Brightness** affects the whole photo.  **Shadows** gives darker pixels more weight,  and **Highlights** does the opposite.  you can see the original above the controls and the edited photo below them.

you can also adjust **Contrast**,  **Colour**,  **Warmth** and **Tint**,  or try **Black and white**,  **Sepia** and **Vivid**.  under **Rotate and crop**,  the sliders select how much of the photo you keep after rotation. for example,  setting the horizontal range to 25–75% keeps the middle half.

click **Download edited photo** to save a PNG.  if you uploaded `kingston.jpg`,  you’ll get `kingston_edited.png`.

## what i learned

the first time i ran the project in PyCharm,  it finished with exit code 0 and i was still sitting there wondering where the app was.  that’s when i learned why the way i run the file matters.  Streamlit starts a local server and runs the script again whenever i change a slider.  Pillow handles the actual changes to the photo.

i also learned how to look for code i didn’t even know existed.  for example,  how was i supposed to search for `st.file_uploader` if i’d never heard of it?  what i did know was that i wanted people to upload their own photos.  so i learned to start with that,  describe what i wanted the program to do and use Google and Gemini to find examples.

## what i’m proud of

i’m most proud of the shadows and highlights.  where exactly does a shadow end?  i didn’t want a pixel with a brightness of 127 to count as a shadow and one at 128 to suddenly be too bright. the program makes a greyscale copy of the photo and uses each pixel’s brightness to decide how much to change it.  a dark grey pixel gets a stronger shadow adjustment than a light grey one,  and there’s no sudden jump between the two.

## what i’d change

i’d put the original and the edit side by side.  right now,  by the time i scroll down to the edited photo,  i have to scroll back up to compare the two on a small screen.  i’d also add a reset button so i could try another edit without moving every slider back to zero.
