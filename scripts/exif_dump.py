"""Small stand-in for exiftool (not installed here): prints the EXIF fields of a JPEG. usage: exif_dump.py <file>"""
import sys
from PIL import Image, ExifTags
im = Image.open(sys.argv[1]); print(f'{"File Name":<20}: {sys.argv[1]}'); print(f'{"Image Size":<20}: {im.width}x{im.height}')
for k, v in im.getexif().items(): print(f'{ExifTags.TAGS.get(k, k):<20}: {v}')
