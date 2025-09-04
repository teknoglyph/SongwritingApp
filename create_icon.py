from PIL import Image, ImageDraw, ImageFont
import os

# Create a simple app icon
def create_app_icon():
    # Create a 256x256 image with a musical theme
    size = 256
    img = Image.new('RGBA', (size, size), (70, 130, 180, 255))  # Steel blue background
    draw = ImageDraw.Draw(img)
    
    # Draw a musical note
    # Note head (circle)
    note_x, note_y = size//2 - 30, size//2 + 20
    draw.ellipse([note_x-20, note_y-15, note_x+20, note_y+15], fill='white')
    
    # Note stem
    draw.rectangle([note_x+15, note_y-15, note_x+25, note_y-80], fill='white')
    
    # Note flag
    flag_points = [(note_x+25, note_y-80), (note_x+50, note_y-60), (note_x+25, note_y-50)]
    draw.polygon(flag_points, fill='white')
    
    # Add treble clef symbol (simplified)
    clef_x, clef_y = size//2 - 60, size//2 - 40
    draw.ellipse([clef_x-10, clef_y-10, clef_x+10, clef_y+10], outline='white', width=3)
    draw.arc([clef_x-15, clef_y-30, clef_x+15, clef_y+30], 0, 180, fill='white', width=3)
    
    # Add guitar pick shape
    pick_x, pick_y = size//2 + 40, size//2 - 30
    pick_points = [(pick_x, pick_y-20), (pick_x+15, pick_y-10), (pick_x+15, pick_y+10), (pick_x, pick_y+20), (pick_x-15, pick_y+10), (pick_x-15, pick_y-10)]
    draw.polygon(pick_points, fill='gold', outline='white', width=2)
    
    # Save as ICO file
    img.save('app_icon.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
    print("App icon created: app_icon.ico")

if __name__ == "__main__":
    try:
        create_app_icon()
    except ImportError:
        print("PIL not available, creating placeholder icon file...")
        # Create empty ico file as placeholder
        with open('app_icon.ico', 'wb') as f:
            f.write(b'')  # Empty file, PyInstaller will use default
