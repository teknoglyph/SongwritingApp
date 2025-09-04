# Complete key dictionary with all major and minor scales
KEY_SCALES = {
    # Major Keys
    "C": {
        "notes": ["C", "D", "E", "F", "G", "A", "B"],
        "chords": ["C", "Dm", "Em", "F", "G", "Am", "Bdim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "C#": {
        "notes": ["C#", "D#", "E#", "F#", "G#", "A#", "B#"],
        "chords": ["C#", "D#m", "E#m", "F#", "G#", "A#m", "B#dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "Db": {
        "notes": ["Db", "Eb", "F", "Gb", "Ab", "Bb", "C"],
        "chords": ["Db", "Ebm", "Fm", "Gb", "Ab", "Bbm", "Cdim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "D": {
        "notes": ["D", "E", "F#", "G", "A", "B", "C#"],
        "chords": ["D", "Em", "F#m", "G", "A", "Bm", "C#dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "D#": {
        "notes": ["D#", "E#", "F##", "G#", "A#", "B#", "C##"],
        "chords": ["D#", "E#m", "F##m", "G#", "A#", "B#m", "C##dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "Eb": {
        "notes": ["Eb", "F", "G", "Ab", "Bb", "C", "D"],
        "chords": ["Eb", "Fm", "Gm", "Ab", "Bb", "Cm", "Ddim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "E": {
        "notes": ["E", "F#", "G#", "A", "B", "C#", "D#"],
        "chords": ["E", "F#m", "G#m", "A", "B", "C#m", "D#dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "F": {
        "notes": ["F", "G", "A", "Bb", "C", "D", "E"],
        "chords": ["F", "Gm", "Am", "Bb", "C", "Dm", "Edim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "F#": {
        "notes": ["F#", "G#", "A#", "B", "C#", "D#", "E#"],
        "chords": ["F#", "G#m", "A#m", "B", "C#", "D#m", "E#dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "Gb": {
        "notes": ["Gb", "Ab", "Bb", "Cb", "Db", "Eb", "F"],
        "chords": ["Gb", "Abm", "Bbm", "Cb", "Db", "Ebm", "Fdim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "G": {
        "notes": ["G", "A", "B", "C", "D", "E", "F#"],
        "chords": ["G", "Am", "Bm", "C", "D", "Em", "F#dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "G#": {
        "notes": ["G#", "A#", "B#", "C#", "D#", "E#", "F##"],
        "chords": ["G#", "A#m", "B#m", "C#", "D#", "E#m", "F##dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "Ab": {
        "notes": ["Ab", "Bb", "C", "Db", "Eb", "F", "G"],
        "chords": ["Ab", "Bbm", "Cm", "Db", "Eb", "Fm", "Gdim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "A": {
        "notes": ["A", "B", "C#", "D", "E", "F#", "G#"],
        "chords": ["A", "Bm", "C#m", "D", "E", "F#m", "G#dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "A#": {
        "notes": ["A#", "B#", "C##", "D#", "E#", "F##", "G##"],
        "chords": ["A#", "B#m", "C##m", "D#", "E#", "F##m", "G##dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "Bb": {
        "notes": ["Bb", "C", "D", "Eb", "F", "G", "A"],
        "chords": ["Bb", "Cm", "Dm", "Eb", "F", "Gm", "Adim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    "B": {
        "notes": ["B", "C#", "D#", "E", "F#", "G#", "A#"],
        "chords": ["B", "C#m", "D#m", "E", "F#", "G#m", "A#dim"],
        "chord_functions": ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
    },
    
    # Minor Keys (Natural Minor)
    "Cm": {
        "notes": ["C", "D", "Eb", "F", "G", "Ab", "Bb"],
        "chords": ["Cm", "Ddim", "Eb", "Fm", "Gm", "Ab", "Bb"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "C#m": {
        "notes": ["C#", "D#", "E", "F#", "G#", "A", "B"],
        "chords": ["C#m", "D#dim", "E", "F#m", "G#m", "A", "B"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Dm": {
        "notes": ["D", "E", "F", "G", "A", "Bb", "C"],
        "chords": ["Dm", "Edim", "F", "Gm", "Am", "Bb", "C"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "D#m": {
        "notes": ["D#", "E#", "F#", "G#", "A#", "B", "C#"],
        "chords": ["D#m", "E#dim", "F#", "G#m", "A#m", "B", "C#"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Ebm": {
        "notes": ["Eb", "F", "Gb", "Ab", "Bb", "Cb", "Db"],
        "chords": ["Ebm", "Fdim", "Gb", "Abm", "Bbm", "Cb", "Db"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Em": {
        "notes": ["E", "F#", "G", "A", "B", "C", "D"],
        "chords": ["Em", "F#dim", "G", "Am", "Bm", "C", "D"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Fm": {
        "notes": ["F", "G", "Ab", "Bb", "C", "Db", "Eb"],
        "chords": ["Fm", "Gdim", "Ab", "Bbm", "Cm", "Db", "Eb"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "F#m": {
        "notes": ["F#", "G#", "A", "B", "C#", "D", "E"],
        "chords": ["F#m", "G#dim", "A", "Bm", "C#m", "D", "E"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Gm": {
        "notes": ["G", "A", "Bb", "C", "D", "Eb", "F"],
        "chords": ["Gm", "Adim", "Bb", "Cm", "Dm", "Eb", "F"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "G#m": {
        "notes": ["G#", "A#", "B", "C#", "D#", "E", "F#"],
        "chords": ["G#m", "A#dim", "B", "C#m", "D#m", "E", "F#"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Am": {
        "notes": ["A", "B", "C", "D", "E", "F", "G"],
        "chords": ["Am", "Bdim", "C", "Dm", "Em", "F", "G"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "A#m": {
        "notes": ["A#", "B#", "C#", "D#", "E#", "F#", "G#"],
        "chords": ["A#m", "B#dim", "C#", "D#m", "E#m", "F#", "G#"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Bbm": {
        "notes": ["Bb", "C", "Db", "Eb", "F", "Gb", "Ab"],
        "chords": ["Bbm", "Cdim", "Db", "Ebm", "Fm", "Gb", "Ab"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    },
    "Bm": {
        "notes": ["B", "C#", "D", "E", "F#", "G", "A"],
        "chords": ["Bm", "C#dim", "D", "Em", "F#m", "G", "A"],
        "chord_functions": ["i", "ii°", "III", "iv", "v", "VI", "VII"]
    }
}

def get_key_info(key):
    """Get complete information about a key"""
    return KEY_SCALES.get(key, None)

def get_all_major_keys():
    """Get all major keys"""
    return [key for key in KEY_SCALES.keys() if not key.endswith('m')]

def get_all_minor_keys():
    """Get all minor keys"""
    return [key for key in KEY_SCALES.keys() if key.endswith('m')]

def get_relative_minor(major_key):
    """Get the relative minor of a major key"""
    major_keys = ["C", "G", "D", "A", "E", "B", "F#", "Db", "Ab", "Eb", "Bb", "F"]
    minor_keys = ["Am", "Em", "Bm", "F#m", "C#m", "G#m", "D#m", "Bbm", "Fm", "Cm", "Gm", "Dm"]
    
    try:
        index = major_keys.index(major_key)
        return minor_keys[index]
    except ValueError:
        return None

def get_relative_major(minor_key):
    """Get the relative major of a minor key"""
    minor_keys = ["Am", "Em", "Bm", "F#m", "C#m", "G#m", "D#m", "Bbm", "Fm", "Cm", "Gm", "Dm"]
    major_keys = ["C", "G", "D", "A", "E", "B", "F#", "Db", "Ab", "Eb", "Bb", "F"]
    
    try:
        index = minor_keys.index(minor_key)
        return major_keys[index]
    except ValueError:
        return None
