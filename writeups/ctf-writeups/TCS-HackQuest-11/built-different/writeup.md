# Built Different — TCS HackQuest (100 pts)

> Every picture has an angle. This one has an attitude. It was never meant to be like the others. It was built different.

**Flag:** `HQ11{4e791f1966d30b3df0ffab892cf44361}`

![The visible challenge image](screenshots/01-challenge.png)

---

## 1. The handout

The ZIP contains a single file:

```text
aB40e48C37.jpg
JPEG, 1024 x 1432, baseline DCT, 500,822 bytes
EXIF Artist: CK
```

The visible picture is a LEGO-style robot holding a blue holographic tablet. There is no readable text in the image, and the metadata is deliberately minimal: no comment, no description, no obvious hidden field.

At first glance it looks like an ordinary AI-generated image. The interesting part is not in the pixels you can see, but in how much pixel data the file actually contains.

## 2. A normal decoder reports something strange

A verbose decode is the quickest way to see whether the file is structurally normal:

```bash
djpeg -verbose aB40e48C37.jpg > /dev/null
```

```text
Start Of Frame 0xc0: width=1024, height=1432, components=3
...
Start Of Scan: 3 components
  Ss=0, Se=63, Ah=0, Al=0
Corrupt JPEG data: 48653 extraneous bytes before marker 0xd9
End Of Image
```

The header says the image is **1432 pixels tall**, but the compressed scan contains **48,653 extra bytes**. A normal decoder draws exactly 1432 rows, stops, and treats everything after that as "extraneous" data. That is why the hidden part never shows up in an image viewer.

The warning is the clue: the file contains more scanlines than it admits to.

## 3. The height is just a header field

A JPEG is a sequence of markers:

```text
SOI -> APP0 -> APP1 (EXIF) -> DQT -> SOF0 -> DHT -> SOS -> scan data -> EOI
```

The **SOF0** marker (`FF C0`) stores the frame size. Immediately after the marker and length, the layout is:

```text
precision (1 byte)
height    (2 bytes, big-endian)
width     (2 bytes, big-endian)
components ...
```

In this file SOF0 starts at `0xCE`, and the height bytes at `SOF0+5` are `05 98`, which is **1432**. The compressed scan data does not contain a matching "number of rows" field. The decoder simply trusts the header.

That means we can copy the file, change the two height bytes to a larger value, and ask the decoder to draw more rows. The compressed data itself is untouched.

## 4. Decoding the patched copy

We patch the height from 1432 to 1600 and decode again:

```python
from pathlib import Path

data = bytearray(Path("aB40e48C37.jpg").read_bytes())
i = data.find(b"\xff\xc0")                 # SOF0
print("SOF0 at", hex(i), "height",
      int.from_bytes(data[i+5:i+7], "big"))

data[i+5:i+7] = (1600).to_bytes(2, "big")  # 1432 -> 1600
Path("patched.jpg").write_bytes(data)
```

```bash
python3 patch.py aB40e48C37.jpg 1600 patched.jpg
# SOF0 at 0xce: height 1432 -> 1600

python3 -c "from PIL import Image; print(Image.open('patched.jpg').size)"
# (1024, 1600)
```

The decoder now reads the extra entropy data as additional scanlines. The bottom of the taller image contains the hidden message in red:

```text
Secret: HQ11{4e791f1966d30b3df0ffab892cf44361}.
```

![Real terminal session: the actual commands and the accepted flag](screenshots/terminal-built-different.png)

![Bottom rows of the patched image with the flag](screenshots/03-flag.png)

## 5. Why the trick works

A JPEG decoder trusts the SOF0 height. It has no reason to compare the declared height with the amount of entropy-coded data in the scan, and the format has no checksum that binds the two together. If the header says 1432, the decoder stops at 1432 and silently discards the rest.

The challenge hint ("every picture has an angle... it was built different") is pointing at exactly this mismatch: the image's declared shape is not the shape of the data actually stored inside it. Changing one header value reveals the rows that were never meant to be displayed.

## 6. Flag

```text
HQ11{4e791f1966d30b3df0ffab892cf44361}
```

![Platform accepting the flag](screenshots/04-platform-valid.png)

## Quick reference

```bash
cd "TCS HACQUEST/Built Different"

djpeg -verbose evidence/aB40e48C37.jpg > /dev/null
python3 patch_height.py evidence/aB40e48C37.jpg 1600 patched.jpg
python3 -c "from PIL import Image; print(Image.open('patched.jpg').size)"
# (1024, 1600)
```

**Flag:** `HQ11{4e791f1966d30b3df0ffab892cf44361}`
