# PyDFTWatermark

A program written in Python and using the OpenCV module that adds a hidden watermark to the Fourier transform layer of an image. It offers better concealment and tamper-resistant properties than traditional watermarks.
(Chinese version see [here](/README.zh-TW.md))

## Install

You can use the following command to get the full code and testing images:
```bash
git https://github.com/OwOb/PyDFTWatermark
cd PyDFTWatermark
```
Before running the program, you need to install Python and OpenCV modules.
You can install Python [here](https://www.python.org/downloads/) and install the OpenCV module using `pip`.
```bash
pip install opencv-python
```

## Usage and Arguments
After installation, you can use Python to run code. The usage is as follows:
```bash
python PyDFTWatermark.py [-h] [-cs CS] [-ch [0, 1, 2]] [-t TEXT] [-p X(,Y)] [-s [1-100]] [-th [1-10]] [-b [0-15]] [-d [8, 16, 32, 64]] [-q [0-100]] ACTION INPUT OUTPUT
```

### Positional Arguments:
```
ACTION        Select the action want to do. Must be "add" or "check".
INPUT         The path to the input image.
OUTPUT        The path to the output image.
```
### options:
```
-h, --help                          Show the help message.
-cs, --color-space CS               Select the color space for color image. If
                                    the input image is gray (one channel), this
                                    option will be ignored. Must be one of "RGB",
                                    "HSV", "HLS", "YCrCb", "YUV", or "XYZ".
                                    (Default: "YCrCb")
-ch, --channel [0, 1, 2]            Select the channel to add or check the
                                    watermark. If the input image is gray (one
                                    channel), this option will be ignored. Must
                                    be 0, 1, or 2. (Default: 1)
-t, --text TEXT                     The text you wish to add to the watermark. If
                                    the action is "check", this option will be
                                    ignored. (Default: "PyDFTWatermark")
-p, --text-position X(,Y)           The percentage of the watermark text position
                                    from the center. The smaller the number, the
                                    closer it is to the center. It only accepts
                                    values from 0 to 100. Note: Too large or too
                                    small value may be out of the image boundary.
                                    If the action is "check", this option will be
                                    ignored. (Default: "80,80")
-s, --text-scale [1-100]            The scale of the watermark text. The larger
                                    the value, the larger the text. It only
                                    accepts values from 1 to 100. If the action
                                    is "check", this option will be ignored.
                                    Note: The unit of the value is not pixels.
                                    Note: Too large value may be out of the image
                                    boundary, and too small value may not be
                                    visible. (Default: 10)
-th, --text-thickness [1-10]        The thickness of the watermark text. The
                                    larger the value, the thicker the text. It
                                    only accepts values from 1 to 10. If the
                                    action is "check", this option will be
                                    ignored. Note: The unit of the value is not
                                    pixels. Note: Too large value may be
                                    unrecognizable, and too small value may not
                                    be visible.(Default: 2)
-b, --text-brightness [0-15]        The brightness of the watermark text. The
                                    larger the value, the brighter the text. It
                                    only accepts values from 1 to 15. If the
                                    action is "check", this option will be
                                    ignored. (Default: 5)
-d, --output-depth [8, 16, 32, 64]  The depth of output image in bits. If the
                                    format of output image is not support that
                                    depth, will find a suitable value. Must be 8,
                                    16, 32, or 64. (Default: 8)
-q, --jpeg-quality [0-100]          The quality of JPEG output image. It only
                                    accepts values from 0 to 100. If the format
                                    of output image is not JPEG, this option will
                                    be ignored. (Default: 95)
```

## Example
```bash
python PyDFTWatermark.py add "input.png" "output.png"
python PyDFTWatermark.py check "output.png" "watermark.png"
```

### Example 1 - (SSIM: 0.99991246)
<table align="center">
  <tr align="center">
    <td><b>Input Image</b></td>
    <td><b>Output Image</b></td>
    <td><b>Watermark Channel</b></td>
  </tr>
  <tr>
    <td><img src="images/pexels-photo-60628-input.png"></td>
    <td><img src="images/pexels-photo-60628-output.png"><div></td>
    <td><img src="images/pexels-photo-60628-watermark.png"></td>
  </tr>
</table>

### Example 2 - (SSIM: 0.99976017)
<table align="center">
  <tr align="center">
    <td><b>Input Image</b></td>
    <td><b>Output Image</b></td>
    <td><b>Watermark Channel</b></td>
  </tr>
  <tr>
    <td><img src="images/pexels-photo-2662116-input.png"></td>
    <td><img src="images/pexels-photo-2662116-output.png"></td>
    <td><img src="images/pexels-photo-2662116-watermark.png"></td>
  </tr>
</table>

### Example 3 - (SSIM: 0.99975972)
<table align="center">
  <tr align="center">
    <td><b>Input Image</b></td>
    <td><b>Output Image</b></td>
    <td><b>Watermark Channel</b></td>
  </tr>
  <tr>
    <td><img src="images/pexels-photo-12857252-input.png"></td>
    <td><img src="images/pexels-photo-12857252-output.png"></td>
    <td><img src="images/pexels-photo-12857252-watermark.png"></td>
  </tr>
</table>
