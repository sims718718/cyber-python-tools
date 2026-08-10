# lsb-steganography

Demonstrates Least Significant Bit (LSB) steganography—a technique for hiding information within an image by modifying the least significant bits of pixel RGB values.

## What it does

The tool hides one of eight predefined 3-bit codebook messages into random pixels of a BMP image by OR-ing bits into the RGB values. Each message is a 3-bit binary sequence that encodes a location, action, or timing instruction from a dead-drop codebook.

The eight codebook messages are:
1. `000` - Dead Drop @
2. `001` - Corner of Lexington Ave and E 48th Street
3. `010` - Corner of Madison Ave and E 34th Street
4. `011` - Drop Package in Potted Plant outside Wells Fargo
5. `100` - Drop Package in Golf Garbage Can
6. `101` - 12 PM Sharp
7. `110` - 7 AM Sharp
8. `111` - Abort if you see a Red Rose

## Usage

```bash
python lsb_steganography.py
```

Running the script will:
1. Prompt for an input image filename (BMP format)
2. Display the available codebook messages
3. Allow you to select one or more messages to encode (enter `1`–`8` to add messages)
4. Show available options:
   - `0` - Execute the steganography encoding
   - `?` - Print the selected binary list
   - `q` - Exit the program
5. When executing (option `0`), prompt for an output filename for the steganographically altered image

The tool will randomly select pixels and embed the selected 3-bit messages by OR-ing the bits into the least significant bit positions of the red, green, and blue channels.

## Example

`monaLisaSteg.bmp` is provided as an example output showing the tool's capabilities when applied to the `monalisa.bmp` cover image.

## Requirements

- **Python 3**
- **Pillow** (`pip install pillow`)

## Author

Raven Sims
