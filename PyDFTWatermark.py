from argparse import ArgumentParser, HelpFormatter, ArgumentTypeError
from pathlib import Path
from typing import Any, NoReturn
import sys

import cv2
import numpy as np



# color space conversion codes which convert BGR to XXX
BGR2XXX_CODE: dict[str, int] = {
    'RGB':   cv2.COLOR_BGR2RGB,
    'HSV':   cv2.COLOR_BGR2HSV,
    'HLS':   cv2.COLOR_BGR2HLS,
    'YCrCb': cv2.COLOR_BGR2YCrCb,
    'YUV':   cv2.COLOR_BGR2YUV,
    'XYZ':   cv2.COLOR_BGR2XYZ,
}

# color space conversion codes which convert XXX to BGR
XXX2BGR_CODE: dict[str, int] = {
    'RGB':   cv2.COLOR_RGB2BGR,
    'HSV':   cv2.COLOR_HSV2BGR,
    'HLS':   cv2.COLOR_HLS2BGR,
    'YCrCb': cv2.COLOR_YCrCb2BGR,
    'YUV':   cv2.COLOR_YUV2BGR,
    'XYZ':   cv2.COLOR_XYZ2BGR,
}

# the mapping from file extension to the list of the image depth can be supported
EXT_SUPPORT_DEPTH: dict[str, list[int]] = {
    '.exr':  [32],
    '.hdr':  [8, 16, 32],
    '.jp2':  [8, 16],
    '.jxl':  [8, 16, 32],
    '.pam':  [8, 16],
    '.pgm':  [8, 16],
    '.pic':  [8, 16, 32],
    '.png':  [8, 16],
    '.ppm':  [8, 16],
    '.tiff': [8, 16, 32, 64]
}


def perror(*args: Any, **kwargs: Any) -> None:
    '''print the message to stderr'''
    print(*args, **kwargs, file=sys.stderr)


def perror_exit(*args: Any, **kwargs: Any) -> NoReturn:
    '''print the message to stderr and exit program'''
    perror('Error:', *args, **kwargs)
    sys.exit(1)


def convert_to_float32(img: np.ndarray) -> np.ndarray:
    '''convert the pixel type of the image to `np.float32` in the range [0, 1]'''
    img_type = img.dtype.type
    if issubclass(img_type, np.uint8):
        return img.astype(np.float32) / 255.0
    if issubclass(img_type, np.uint16):
        return img.astype(np.float32) / 65535.0
    if issubclass(img_type, np.float32):
        return img
    if issubclass(img_type, np.float64):
        return img.astype(np.float64)
    perror_exit(f'Unexpected type: {img_type}')


def convert_from_float32(img: np.ndarray, depth: int) -> np.ndarray:
    '''convert the pixel type of the image to match the depth'''
    if depth == 8:
        return np.round(img * 255.0).astype(np.uint8)
    if depth == 16:
        return np.round(img * 65535.0).astype(np.uint16)
    if depth == 32:
        return img
    if depth == 64:
        return img.astype(np.float64)
    perror_exit(f'Unexpected image depth: "{depth}"')


def convert_with_mappig(img: np.ndarray, cs: str, mapping: dict[str, int]) -> np.ndarray:
    '''convert the image color space with conversion code mapping'''
    if cs == 'BGR':
        return img
    color_space_code = mapping.get(cs)
    if color_space_code is None:
        perror_exit(f'Unexpected color space "{cs}".')
    return cv2.cvtColor(img, color_space_code)


def convert_to_color_space(img: np.ndarray, cs: str) -> np.ndarray:
    '''convert image color space from BGR to XXX'''
    return convert_with_mappig(img, cs, BGR2XXX_CODE)


def convert_to_bgr(img: np.ndarray, cs: str) -> np.ndarray:
    '''convert image color space from XXX to BGR'''
    return convert_with_mappig(img, cs, XXX2BGR_CODE)


def find_suitable_depth(ext: str, depth: int) -> int:
    '''determine the most suitable image depth based on the given image extension and depth'''
    support_depth = EXT_SUPPORT_DEPTH.get(ext)
    if support_depth is None:
        return 8
    suitable_depth = support_depth[0]
    for sd in support_depth:
        if sd < depth and suitable_depth < sd:
            suitable_depth = sd
    return suitable_depth


def image_write(path: str | Path, img: np.ndarray, depth: int = 8) -> None:
    '''write image data to file with suitable depth'''
    path = Path(path)
    ext = path.suffix
    depth = find_suitable_depth(ext, depth)
    img = np.clip(img, 0.0, 1.0)
    img = convert_from_float32(img, depth)
    if ext in ('.jpeg', '.jpg', '.jpe'):
        cv2.imwrite(str(path), img, [cv2.IMWRITE_JPEG_QUALITY, args.quality])
    else:
        cv2.imwrite(str(path), img)


class CustomHelpFormatter(HelpFormatter):
    '''custom help formatter for only showing one option'''
    def _format_action_invocation(self, action):
        if not action.option_strings or action.nargs == 0:
            return super()._format_action_invocation(action)
        default = self._get_default_metavar_for_optional(action)
        args_string = self._format_args(action, default)
        return f'{", ".join(action.option_strings)} {args_string}'


def validate_pos(s: str) -> tuple[int, int]:
    '''valid the format of the position of the text'''
    pos_str = s.split(',')
    if len(pos_str) == 1:
        pos_x = int(pos_str[0])
        pos = (pos, pos)
    elif len(pos_str) == 2:
        pos = (int(pos_str[0]), int(pos_str[1]))
    else:
        raise ArgumentTypeError(f'Not a valid format of the position: {s!r}')
    if 0 <= pos[0] <= 100 and 0 <= pos[1] <= 100:
        return pos
    raise ArgumentTypeError(f'The value of the position is out of the range: {pos!r}')


def main():
    '''main function'''
    # parse arguments
    custom_formatter_class = lambda prog: CustomHelpFormatter(prog, max_help_position=40)
    parser = ArgumentParser(formatter_class=custom_formatter_class)
    # parser = ArgumentParser()
    parser.add_argument(
        'action',
        type=str,
        metavar='ACTION',
        choices=('add', 'check'),
        help='Select the action want to do. Must be "add" or "check".'
    )
    parser.add_argument(
        '-cs', '--color-space',
        dest='color_space',
        type=str,
        metavar='CS',
        choices=('RGB', 'HSV', 'HLS', 'YCrCb', 'YUV', 'XYZ'),
        default='YCrCb',
        help='Select the color space for color image. '
             'If the input image is gray (one channel), this option will be ignored. '
             'Must be one of "RGB", "HSV", "HLS", "YCrCb", "YUV", or "XYZ". (Default: "YCrCb")'
    )
    parser.add_argument(
        '-ch', '--channel',
        type=int,
        metavar='[0, 1, 2]',
        choices=(0, 1, 2),
        default=1,
        help='Select the channel to add or check the watermark. '
             'If the input image is gray (one channel), this option will be ignored. '
             'Must be 0, 1, or 2. (Default: 1)'
    )
    parser.add_argument(
        '-t', '--text',
        type=str,
        metavar='TEXT',
        default='PyDFTWatermark',
        help='The text you wish to add to the watermark. '
             'If the action is "check", this option will be ignored. '
             '(Default: "PyDFTWatermark")'
    )
    parser.add_argument(
        '-p', '--text-position',
        dest='position',
        type=validate_pos,
        metavar='X(,Y)',
        default=(80, 80),
        help='The percentage of the watermark text position from the center. '
             'The smaller the number, the closer it is to the center. '
             'It only accepts values from 0 to 100. '
             'Note: Too large or too small value may be out of the image boundary. '
             'If the action is "check", this option will be ignored. '
             '(Default: "80,80")'
    )
    parser.add_argument(
        '-s', '--text-scale',
        dest='scale',
        type=int,
        metavar='[1-100]',
        choices=range(1, 101),
        default=10,
        help='The scale of the watermark text. '
             'The larger the value, the larger the text. '
             'It only accepts values from 1 to 100. '
             'If the action is "check", this option will be ignored. '
             'Note: The unit of the value is not pixels. '
             'Note: Too large value may be out of the image boundary, '
             'and too small value may not be visible. '
             '(Default: 10)'
    )
    parser.add_argument(
        '-th','--text-thickness',
        dest='thickness',
        type=int,
        metavar='[1-10]',
        choices=range(1, 11),
        default=2,
        help='The thickness of the watermark text. '
             'The larger the value, the thicker the text. '
             'It only accepts values from 1 to 10. '
             'If the action is "check", this option will be ignored. '
             'Note: The unit of the value is not pixels. '
             'Note: Too large value may be unrecognizable, '
             'and too small value may not be visible.'
             '(Default: 2)'
    )
    parser.add_argument(
        '-b', '--text-brightness',
        dest='brightness',
        type=int,
        metavar='[0-15]',
        choices=range(0, 16),
        default=5,
        help='The brightness of the watermark text. '
             'The larger the value, the brighter the text. '
             'It only accepts values from 1 to 15. '
             'If the action is "check", this option will be ignored. '
             '(Default: 5)'
    )
    parser.add_argument(
        '-d', '--output-depth',
        dest='depth',
        type=int,
        metavar='[8, 16, 32, 64]',
        choices=(8, 16, 32, 64),
        default=8,
        help='The depth of output image in bits. '
             'If the format of output image is not support that depth, will find a suitable value. '
             'Must be 8, 16, 32, or 64. (Default: 8)'
    )
    parser.add_argument(
        '-q', '--jpeg-quality',
        dest='quality',
        type=int,
        metavar='[0-100]',
        choices=range(0, 101),
        default=95,
        help='The quality of JPEG output image. '
             'It only accepts values from 0 to 100. '
             'If the format of output image is not JPEG, this option will be ignored. '
             '(Default: 95)'
    )
    parser.add_argument(
        'input',
        type=str,
        metavar='INPUT',
        help='The path to the input image.'
    )
    parser.add_argument(
        'output',
        type=str,
        metavar='OUTPUT',
        help='The path to the output image.'
    )
    args = parser.parse_args()

    # read input image
    img = cv2.imread(args.input, cv2.IMREAD_UNCHANGED)
    if img is None:
        perror_exit('Cannot open input file as image')

    # convert image type
    img = convert_to_float32(img)

    # get number of channels
    channels_number = img.shape[-1] if img.ndim == 3 else 1

    # convert image to color space and get the specify channel
    if channels_number == 1:
        channel = img
    else:
        img_cs = convert_to_color_space(img[...,:3], args.color_space)
        channel = img_cs[..., args.channel]

    # dft
    channel = cv2.dft(channel, flags=cv2.DFT_COMPLEX_OUTPUT)
    channel = np.fft.fftshift(channel)

    # check watermark
    if args.action == 'check':
        channel = (20.0 / 255.0) * np.log(cv2.magnitude(channel[...,0], channel[...,1]))
        image_write(args.output, channel, args.depth)
        return

    # add watermark
    text_font = cv2.FONT_HERSHEY_SIMPLEX    # cv2.FONT_HERSHEY_DUPLEX
    text_shape = cv2.getTextSize(args.text, text_font, args.scale / 10.0, 1)[0]
    text_pos = (
        round((channel.shape[1] * (100 + args.position[0]) - text_shape[0] * args.position[0] * 2) / 200),
        round((channel.shape[0] * (100 + args.position[1]) - text_shape[1] * args.position[0] * 2) / 200)
    )
    cv2.putText(
        channel, args.text, text_pos, text_font,
        args.scale / 10.0, ((1 << args.brightness),), args.thickness, bottomLeftOrigin=False
    )
    
    # idft
    channel = np.fft.ifftshift(channel)
    channel = cv2.idft(channel, flags=cv2.DFT_SCALE | cv2.DFT_REAL_OUTPUT)
    
    # save output image
    if channels_number == 1:
        img = channel
    else:
        img_cs[..., args.channel] = channel
        img[...,:3] = convert_to_bgr(img_cs, args.color_space)
    image_write(args.output, img, args.depth)


if __name__ == '__main__':
    main()
