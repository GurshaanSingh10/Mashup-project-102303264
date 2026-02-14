# Mashup Generator – Roll No. 102303264

This submission contains two parts:

1. **Command line Python program**
2. **Web application (hosted online)**

---

## Program 1 – Command Line Application

**File name:** `102303264.py`

### Purpose
The script builds an audio mashup from multiple songs of a given singer.  
It is executed from the terminal and accepts user parameters to control how many source videos are used, how many seconds are taken from each, and what the final output file should be called.

### Command Format
```bash
python 102303264.py "<SingerName>" <NumberOfVideos> <AudioDuration> <OutputFileName>
```

### Example
```bash
python 102303264.py "Sharry Maan" 20 25 mashup.mp3
```

### What the Program Does
The pipeline is organized into stages:

1. Collect inputs from command line arguments.
2. Validate:
   - correct number of parameters  
   - numeric values where required  
   - positive ranges  
3. Fetch videos for the requested artist.
4. Extract audio tracks.
5. Trim each track to the requested duration.
6. Combine all clips into a single file.
7. Save the merged output with the provided name.
8. Handle errors using exception management and display meaningful messages.

### Libraries Typically Used
Common packages suitable for implementation include:
- `yt_dlp` for downloading
- `moviepy` or `pydub` for audio work

---

## Program 2 – Web Service

### Live Link
https://mashup-repo-1.vercel.app/

### Features
The web interface allows a user to:

- enter performer name  
- choose number of videos  
- set clip duration  
- provide an email address  

After submission, the system prepares the mashup, compresses the result, and returns the archive.

### Project Structure
```
app.py
templates/
    index.html
requirements.txt
```

### Running Locally
```bash
pip install -r requirements.txt
python app.py
```

---

## Notes
- Input validation is applied to prevent invalid requests.
- Failures during processing are captured and reported instead of crashing.
- The architecture separates UI, processing, and file handling so components can be replaced or upgraded easily.