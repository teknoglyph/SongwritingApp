# Professional Songwriting & Composing App

A comprehensive songwriting application with advanced chord management, lyric tools, and music theory features.

## Features

### 🎵 Core Songwriting Tools
- **Lyrics Editor** with built-in rhyme and synonym finder
- **Chord Progression Editor** with real-time validation
- **Chord+Lyrics Arranger** for proper alignment (Ultimate Guitar style)
- **Guitar Tablature Editor** with conversion tools
- **Song Structure Templates** (Verse-Chorus, 12-bar Blues, AABA, etc.)

### 🎸 Chord Management
- **150+ Professional Chord Library** (Major, Minor, 7th, sus, dim, aug, power chords)
- **Visual Chord Diagrams** with proper fretboard display
- **Chord Diagram Panel** showing all song chords (like Ultimate Guitar)
- **Chord Selector** with search and category filters
- **Chord Validation** with real-time highlighting

### 🎼 Music Theory Tools
- **Key Dictionary** with all 24 major/minor scales
- **Scale Notes & Chord Progressions** for each key
- **Transpose Functionality** (±8 semitones) with automatic chord updates
- **Relative Major/Minor** relationships
- **Common Chord Progressions** (Pop, Jazz, Folk, etc.)

### 📝 Writing Assistance
- **Built-in Rhyme Database** (200+ words with rhymes)
- **Comprehensive Thesaurus** (100+ words with synonyms)
- **Word Lookup** - Double-click any word for rhymes/synonyms
- **Smart Search** for partial word matches

### 💾 Project Management
- **Save/Load Projects** (.swp format)
- **Export to Word/PDF** with professional formatting
- **Keyboard Shortcuts** (Ctrl+N, Ctrl+O, Ctrl+S, etc.)
- **Auto-save functionality**

### 🎨 User Interface
- **Professional GUI** with tabbed interface
- **Text Size Controls** (8-24pt range)
- **Real-time Chord Diagrams** 
- **Responsive Design** with scrollable panels

## Installation & Setup

### Prerequisites
- Windows 10/11
- Python 3.7+ (for development)
- Internet connection (for initial setup)

### Quick Start (Executable)
1. Run `build_executable.bat` to create standalone .exe
2. Find `SongwritingApp.exe` in the `SongwritingApp_Distribution` folder
3. Double-click to run - no Python installation required!

### Development Setup
1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python songwriting_app_complete.py
   ```

## File Structure

```
SongwritingApp/
├── songwriting_app_complete.py    # Main application
├── word_database.py               # Rhyme & synonym database
├── key_dictionary.py              # Music theory scales & chords
├── requirements.txt               # Python dependencies
├── build_executable.bat           # Build script for .exe
├── README.md                      # This file
├── LICENSE.txt                    # License information
└── dist/                          # Generated executable folder
    └── SongwritingApp.exe
```

## How to Use

### Creating a New Song
1. **File → New Project** (or Ctrl+N)
2. Enter song info (Title, Artist, BPM, Key)
3. Write lyrics in the left panel
4. Add chords in the right panel
5. Use **Chord+Lyrics Arranger** for proper alignment

### Chord Management
- **Insert Chord** button - Browse and select from 150+ chords
- **Double-click chords** to see visual diagrams
- **Transpose ↑/↓** buttons to change key
- **Chord diagrams** appear automatically at bottom

### Writing Assistance
- **Double-click any word** in lyrics for rhymes/synonyms
- **Right-click words** for quick lookup menu
- Use **Key Dictionary** to find chords that work together

### Project Management
- **Ctrl+S** to save project
- **Ctrl+O** to open existing project
- **Export** to Word/PDF for sharing

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+N | New Project |
| Ctrl+O | Open Project |
| Ctrl+S | Save Project |
| Ctrl+Shift+S | Save Project As |
| Ctrl+Q | Exit Application |
| A+ / A- | Increase/Decrease Text Size |

## Chord Library

### Supported Chord Types
- **Major**: C, D, E, F, G, A, B (+ sharps/flats)
- **Minor**: Cm, Dm, Em, Fm, Gm, Am, Bm (+ sharps/flats)
- **7th Chords**: C7, D7, E7, etc.
- **Major 7th**: Cmaj7, Dmaj7, etc.
- **Minor 7th**: Cm7, Dm7, etc.
- **Suspended**: Csus2, Csus4, etc.
- **Power Chords**: C5, D5, E5, etc.
- **Add9**: Cadd9, Dadd9, etc.
- **6th Chords**: C6, D6, etc.
- **Diminished**: Cdim, Ddim, etc.

### Multiple Fingering Positions
Each chord includes 2-3 different fingering positions for variety and playability.

## Music Theory Features

### Key Dictionary
- All 12 major keys with proper scale notes
- All 12 minor keys with natural minor scales
- Diatonic chord progressions for each key
- Roman numeral analysis (I, ii, iii, IV, V, vi, vii°)
- Common progressions for different styles

### Transpose Functionality
- Transpose up/down by semitones (±8 steps max)
- Automatic chord updates throughout the song
- Maintains chord types (minor, 7th, sus, etc.)
- Visual feedback showing current transpose steps

## Word Database

### Rhyme Database
200+ common songwriting words with 8-12 rhymes each:
- Emotions: love, heart, soul, dream, hope, fear
- Time: time, day, night, year, moment
- Nature: sun, moon, star, fire, water, wind
- Colors: blue, red, green, black, white, gold
- Actions: run, walk, sing, dance, fly, fall

### Synonym Database  
100+ words with 6-10 synonyms each:
- Descriptive: beautiful, big, small, good, bad
- Emotions: happy, sad, angry, love, hate
- Actions: walk, run, talk, look, think, feel
- Time: fast, slow, early, late, always, never

## Export Options

### Word Document Export
- Professional formatting with song structure
- Includes title, artist, key, BPM information
- Separate sections for lyrics, chords, and tabs
- Courier New font for chord alignment

### PDF Export
- Clean, printable format
- Optimized for musicians and performers
- Includes all song metadata
- Professional layout

## Troubleshooting

### Common Issues

1. **"Module not found" errors**:
   - Run `pip install -r requirements.txt`
   - Ensure Python 3.7+ is installed

2. **Executable won't build**:
   - Install PyInstaller: `pip install pyinstaller`
   - Run as administrator if needed
   - Check antivirus isn't blocking the build

3. **Chords not transposing**:
   - Ensure chords are in valid format (C, Am, F7, etc.)
   - Use "Clear Invalid" button to remove invalid text

4. **Chord diagrams not showing**:
   - Type valid chord names in the chord area
   - Check that chords are recognized (highlighted in green)

### Performance Tips
- Keep chord progressions under 50 unique chords for best performance
- Use "Clear Invalid" regularly to maintain clean chord data
- Save projects frequently (Ctrl+S)

## Technical Details

### Dependencies
- **tkinter**: GUI framework (built into Python)
- **python-docx**: Word document export
- **reportlab**: PDF generation
- **requests**: Web functionality (future features)
- **beautifulsoup4**: HTML parsing (future features)

### File Formats
- **Project files**: .swp (JSON format)
- **Export formats**: .docx, .pdf
- **Backup format**: .json (compatible)

## Version History

### v1.0 (Current)
- Complete songwriting suite
- 150+ chord library with visual diagrams
- Built-in rhyme/synonym database
- Key dictionary with music theory
- Project save/load functionality
- Professional export options

## License

This software is provided for educational and personal use and was built using AI assisted development using Claude

## Support

For issues, feature requests, or questions:
1. Check the troubleshooting section above
2. Ensure you're using the latest version
3. Verify all dependencies are installed correctly

## Contributing

To add more chords, rhymes, or features:
1. Edit the respective database files
2. Test thoroughly with the application
3. Rebuild the executable using `build_executable.bat`

---

**Enjoy creating amazing songs with the Professional Songwriting App!** 🎵🎸
