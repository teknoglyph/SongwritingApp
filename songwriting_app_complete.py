import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import webbrowser
import requests
from bs4 import BeautifulSoup
from word_database import find_rhymes, find_synonyms, search_rhymes, search_synonyms
from key_dictionary import get_key_info, get_all_major_keys, get_all_minor_keys, get_relative_minor, get_relative_major

# Comprehensive chord dictionary with most common chords
CHORD_SHAPES = {
    # Major Chords
    "C": ["x32010", "032010", "335553"],
    "C#": ["x43121", "x46664", "446664"],
    "Db": ["x43121", "x46664", "446664"],
    "D": ["xx0232", "x57775", "557775"],
    "D#": ["xx1343", "x68886", "668886"],
    "Eb": ["xx1343", "x68886", "668886"],
    "E": ["022100", "079997", "779997"],
    "F": ["133211", "x8101010", "8101010108"],
    "F#": ["244322", "x91111119", "9111111119"],
    "Gb": ["244322", "x91111119", "9111111119"],
    "G": ["320003", "355433", "3x0003"],
    "G#": ["431114", "466544", "4x1114"],
    "Ab": ["431114", "466544", "4x1114"],
    "A": ["x02220", "577655", "5x7655"],
    "A#": ["x13331", "688766", "6x8766"],
    "Bb": ["x13331", "688766", "6x8766"],
    "B": ["x24442", "799877", "7x9877"],
    
    # Minor Chords
    "Cm": ["x35543", "335543", "8101088"],
    "C#m": ["x46654", "446654", "9111199"],
    "Dbm": ["x46654", "446654", "9111199"],
    "Dm": ["xx0231", "x57765", "557765"],
    "D#m": ["xx1342", "x68876", "668876"],
    "Ebm": ["xx1342", "x68876", "668876"],
    "Em": ["022000", "079987", "779987"],
    "Fm": ["133111", "x81010108", "81010108108"],
    "F#m": ["244222", "x91111119", "91111119119"],
    "Gbm": ["244222", "x91111119", "91111119119"],
    "Gm": ["355333", "3x0333", "31033x"],
    "G#m": ["466444", "4x1444", "42144x"],
    "Abm": ["466444", "4x1444", "42144x"],
    "Am": ["x02210", "577555", "5x7555"],
    "A#m": ["x13321", "688666", "6x8666"],
    "Bbm": ["x13321", "688666", "6x8666"],
    "Bm": ["x24432", "799777", "7x9777"],
    
    # 7th Chords
    "C7": ["x32310", "032310", "335353"],
    "C#7": ["x43404", "x46464", "446464"],
    "Db7": ["x43404", "x46464", "446464"],
    "D7": ["xx0212", "x57575", "557575"],
    "D#7": ["xx1323", "x68686", "668686"],
    "Eb7": ["xx1323", "x68686", "668686"],
    "E7": ["020100", "079797", "779797"],
    "F7": ["131211", "x8108108", "8108108108"],
    "F#7": ["242322", "x91119119", "91119119119"],
    "Gb7": ["242322", "x91119119", "91119119119"],
    "G7": ["320001", "353433", "3x0001"],
    "G#7": ["431112", "464544", "4x1112"],
    "Ab7": ["431112", "464544", "4x1112"],
    "A7": ["x02020", "575655", "5x7655"],
    "A#7": ["x13131", "686766", "6x8766"],
    "Bb7": ["x13131", "686766", "6x8766"],
    "B7": ["x21202", "797877", "7x9877"],
    
    # Minor 7th Chords
    "Cm7": ["x35343", "335343", "8101088"],
    "C#m7": ["x46454", "446454", "9111199"],
    "Dbm7": ["x46454", "446454", "9111199"],
    "Dm7": ["xx0211", "x57565", "557565"],
    "D#m7": ["xx1322", "x68676", "668676"],
    "Ebm7": ["xx1322", "x68676", "668676"],
    "Em7": ["022030", "079787", "779787"],
    "Fm7": ["131141", "x81010108", "81010108108"],
    "F#m7": ["242252", "x91111119", "91111119119"],
    "Gbm7": ["242252", "x91111119", "91111119119"],
    "Gm7": ["353363", "3x0363", "31033x"],
    "G#m7": ["464474", "4x1474", "42144x"],
    "Abm7": ["464474", "4x1474", "42144x"],
    "Am7": ["x02010", "575585", "5x7585"],
    "A#m7": ["x13121", "686696", "6x8696"],
    "Bbm7": ["x13121", "686696", "6x8696"],
    "Bm7": ["x20202", "797707", "7x9707"],
    
    # Major 7th Chords
    "Cmaj7": ["x32000", "032000", "335453"],
    "C#maj7": ["x43111", "x46564", "446564"],
    "Dbmaj7": ["x43111", "x46564", "446564"],
    "Dmaj7": ["xx0222", "x57675", "557675"],
    "D#maj7": ["xx1333", "x68786", "668786"],
    "Ebmaj7": ["xx1333", "x68786", "668786"],
    "Emaj7": ["021100", "079897", "779897"],
    "Fmaj7": ["133210", "x8101010", "8101010108"],
    "F#maj7": ["244321", "x91111119", "9111111119"],
    "Gbmaj7": ["244321", "x91111119", "9111111119"],
    "Gmaj7": ["320002", "354433", "3x0002"],
    "G#maj7": ["431113", "465544", "4x1113"],
    "Abmaj7": ["431113", "465544", "4x1113"],
    "Amaj7": ["x02120", "576655", "5x7655"],
    "A#maj7": ["x13231", "687766", "6x8766"],
    "Bbmaj7": ["x13231", "687766", "6x8766"],
    "Bmaj7": ["x24342", "798877", "7x9877"],
    
    # Suspended Chords
    "Csus2": ["x30010", "030010", "335533"],
    "Csus4": ["x33010", "033010", "335563"],
    "Dsus2": ["xx0230", "x57755", "557755"],
    "Dsus4": ["xx0233", "x57785", "557785"],
    "Esus2": ["024400", "079977", "779977"],
    "Esus4": ["022200", "079977", "779977"],
    "Fsus2": ["133011", "x8101010", "8101010108"],
    "Fsus4": ["133311", "x8101010", "8101010108"],
    "Gsus2": ["300033", "355433", "3x0033"],
    "Gsus4": ["330013", "355433", "3x0013"],
    "Asus2": ["x02200", "577655", "5x7655"],
    "Asus4": ["x02230", "577655", "5x7655"],
    "Bsus2": ["x24422", "799877", "7x9877"],
    "Bsus4": ["x24452", "799877", "7x9877"],
    
    # Power Chords (5th)
    "C5": ["x355xx", "335xxx", "8101010xxx"],
    "C#5": ["x466xx", "446xxx", "9111111xxx"],
    "D5": ["x577xx", "557xxx", "101212xxx"],
    "D#5": ["x688xx", "668xxx", "111313xxx"],
    "E5": ["x799xx", "779xxx", "121414xxx"],
    "F5": ["x810xx", "8108xxx", "131515xxx"],
    "F#5": ["x911xx", "9119xxx", "141616xxx"],
    "G5": ["355xxx", "3x5xxx", "151717xxx"],
    "G#5": ["466xxx", "4x6xxx", "161818xxx"],
    "A5": ["577xxx", "5x7xxx", "171919xxx"],
    "A#5": ["688xxx", "6x8xxx", "182020xxx"],
    "B5": ["799xxx", "7x9xxx", "192121xxx"],
    
    # Add9 Chords
    "Cadd9": ["x32030", "032030", "335533"],
    "Dadd9": ["x54030", "x57755", "557755"],
    "Eadd9": ["024100", "079977", "779977"],
    "Fadd9": ["133013", "x8101010", "8101010108"],
    "Gadd9": ["320203", "355433", "3x0203"],
    "Aadd9": ["x02420", "577655", "5x7655"],
    "Badd9": ["x21422", "799877", "7x9877"],
    
    # 6th Chords
    "C6": ["x32210", "032210", "335555"],
    "D6": ["xx0202", "x57777", "557777"],
    "E6": ["022120", "079999", "779999"],
    "F6": ["133231", "x8101012", "8101010112"],
    "G6": ["320000", "355455", "3x0000"],
    "A6": ["x02222", "577677", "5x7677"],
    "B6": ["x24444", "799899", "7x9899"],
    
    # Diminished Chords
    "Cdim": ["xx1212", "x34242", "334242"],
    "C#dim": ["xx2323", "x45353", "445353"],
    "Ddim": ["xx0101", "x56464", "556464"],
    "D#dim": ["xx1212", "x67575", "667575"],
    "Edim": ["xx2323", "x78686", "778686"],
    "Fdim": ["xx3434", "x89797", "889797"],
    "F#dim": ["xx4545", "x910810", "9910810"],
    "Gdim": ["xx5656", "x101191011", "10101191011"],
    "G#dim": ["xx6767", "x111210112", "111111210112"],
    "Adim": ["xx7878", "x121311123", "121121311123"],
    "A#dim": ["xx8989", "x131412134", "131131412134"],
    "Bdim": ["xx9101", "x141513145", "141141513145"]
}

class ChordDiagramWindow:
    def __init__(self, parent, chord_name):
        self.window = tk.Toplevel(parent)
        self.window.title(f"Chord: {chord_name}")
        self.window.geometry("350x450")
        self.window.configure(bg='white')
        
        if chord_name in CHORD_SHAPES:
            shapes = CHORD_SHAPES[chord_name]
            
            # Title
            title_label = tk.Label(self.window, text=f"{chord_name} Chord", 
                                 font=("Arial", 16, "bold"), bg='white')
            title_label.pack(pady=10)
            
            for i, shape in enumerate(shapes):
                frame = tk.Frame(self.window, bg='white', relief=tk.RAISED, bd=1)
                frame.pack(fill=tk.X, padx=20, pady=10)
                
                pos_label = tk.Label(frame, text=f"Position {i+1}", 
                                   font=("Arial", 12, "bold"), bg='white')
                pos_label.pack(pady=5)
                
                # Create canvas for chord diagram
                canvas = tk.Canvas(frame, width=250, height=200, bg='white', highlightthickness=0)
                canvas.pack(pady=5)
                
                self.draw_chord_diagram(canvas, shape)
                
                # Fingering text
                finger_label = tk.Label(frame, text=f"Fingering: {shape}", 
                                      font=("Courier", 10), bg='white')
                finger_label.pack(pady=5)
    
    def draw_chord_diagram(self, canvas, fingering):
        # Diagram dimensions
        start_x, start_y = 50, 30
        string_spacing = 30
        fret_height = 25
        num_frets = 5
        
        # Draw title area
        canvas.create_text(125, 15, text="E A D G B E", font=("Arial", 10, "bold"))
        
        # Draw strings (vertical lines)
        for i in range(6):
            x = start_x + i * string_spacing
            canvas.create_line(x, start_y, x, start_y + num_frets * fret_height, 
                             width=2, fill='black')
        
        # Draw frets (horizontal lines)
        for i in range(num_frets + 1):
            y = start_y + i * fret_height
            line_width = 3 if i == 0 else 1  # Nut is thicker
            canvas.create_line(start_x, y, start_x + 5 * string_spacing, y, 
                             width=line_width, fill='black')
        
        # Draw fret numbers
        for i in range(1, num_frets + 1):
            y = start_y + i * fret_height - fret_height/2
            canvas.create_text(start_x - 20, y, text=str(i), font=("Arial", 9))
        
        # Draw finger positions and muted strings
        for i, fret in enumerate(fingering):
            x = start_x + i * string_spacing
            
            if fret == 'x':
                # Draw X for muted string
                canvas.create_text(x, start_y - 15, text="X", 
                                 font=("Arial", 12, "bold"), fill='red')
            elif fret == '0':
                # Draw O for open string
                canvas.create_oval(x-6, start_y-21, x+6, start_y-9, 
                                 outline='black', width=2, fill='white')
            elif fret.isdigit():
                # Draw filled circle for fretted note
                fret_num = int(fret)
                if fret_num <= num_frets:
                    y = start_y + (fret_num - 0.5) * fret_height
                    canvas.create_oval(x-8, y-8, x+8, y+8, 
                                     fill='black', outline='black')
                    # Add finger number (simplified)
                    finger_num = min(fret_num, 4)
                    canvas.create_text(x, y, text=str(finger_num), 
                                     font=("Arial", 8, "bold"), fill='white')

class SongwritingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Songwriting & Composing App")
        self.root.geometry("1000x700")
        
        self.current_key = "C"
        self.transpose_steps = 0
        self.text_size = 11
        
        self.setup_ui()
        
    def setup_ui(self):
        # Menu
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New Project", command=self.new_project, accelerator="Ctrl+N")
        file_menu.add_command(label="Open Project...", command=self.open_project, accelerator="Ctrl+O")
        file_menu.add_command(label="Save Project", command=self.save_project, accelerator="Ctrl+S")
        file_menu.add_command(label="Save Project As...", command=self.save_project_as, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Export to Word", command=self.export_word)
        file_menu.add_command(label="Export to PDF", command=self.export_pdf)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit, accelerator="Ctrl+Q")
        
        # Bind keyboard shortcuts
        self.root.bind('<Control-n>', lambda e: self.new_project())
        self.root.bind('<Control-o>', lambda e: self.open_project())
        self.root.bind('<Control-s>', lambda e: self.save_project())
        self.root.bind('<Control-S>', lambda e: self.save_project_as())
        self.root.bind('<Control-q>', lambda e: self.root.quit())
        
        # Current project file
        self.current_project_file = None
        
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Controls
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0,10))
        
        ttk.Label(control_frame, text="Key:").pack(side=tk.LEFT)
        self.key_var = tk.StringVar(value="C")
        key_combo = ttk.Combobox(control_frame, textvariable=self.key_var, 
                                values=["C", "Cm", "D", "Dm", "E", "Em", "F", "Fm", "G", "Gm", "A", "Am", "B", "Bm"], width=5)
        key_combo.pack(side=tk.LEFT, padx=5)
        key_combo.bind("<<ComboboxSelected>>", self.on_key_change)
        
        ttk.Button(control_frame, text="Transpose ↑", command=lambda: self.transpose(1)).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Transpose ↓", command=lambda: self.transpose(-1)).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Reset", command=self.reset_transpose).pack(side=tk.LEFT, padx=2)
        
        self.transpose_label = ttk.Label(control_frame, text="Steps: 0")
        self.transpose_label.pack(side=tk.LEFT, padx=5)
        
        # Store original chords for reset
        self.original_chords = ""
        
        # Text size controls
        ttk.Label(control_frame, text="Text Size:").pack(side=tk.LEFT, padx=(20,5))
        ttk.Button(control_frame, text="A+", command=lambda: self.change_text_size(2)).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="A-", command=lambda: self.change_text_size(-2)).pack(side=tk.LEFT, padx=2)
        
        # Song info frame
        info_frame = ttk.LabelFrame(main_frame, text="Song Information")
        info_frame.pack(fill=tk.X, pady=(0,10))
        
        # Title and Artist
        title_frame = ttk.Frame(info_frame)
        title_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(title_frame, text="Title:").pack(side=tk.LEFT)
        self.title_entry = ttk.Entry(title_frame, width=20)
        self.title_entry.pack(side=tk.LEFT, padx=5)
        self.title_entry.bind('<KeyRelease>', lambda e: self.update_title())
        
        ttk.Label(title_frame, text="Artist:").pack(side=tk.LEFT, padx=(20,0))
        self.artist_entry = ttk.Entry(title_frame, width=20)
        self.artist_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(title_frame, text="BPM:").pack(side=tk.LEFT, padx=(20,0))
        self.bpm_entry = ttk.Entry(title_frame, width=8)
        self.bpm_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(title_frame, text="Time Sig:").pack(side=tk.LEFT, padx=(20,0))
        self.time_sig_var = tk.StringVar(value="4/4")
        time_sig_combo = ttk.Combobox(title_frame, textvariable=self.time_sig_var, 
                                     values=["4/4", "3/4", "2/4", "6/8", "12/8"], width=6)
        time_sig_combo.pack(side=tk.LEFT, padx=5)
        
        # Content area
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Lyrics
        lyrics_frame = ttk.LabelFrame(content_frame, text="Lyrics")
        lyrics_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0,5))
        
        self.lyrics_text = tk.Text(lyrics_frame, wrap=tk.WORD, font=("Arial", self.text_size))
        lyrics_scroll = ttk.Scrollbar(lyrics_frame, command=self.lyrics_text.yview)
        self.lyrics_text.config(yscrollcommand=lyrics_scroll.set)
        
        self.lyrics_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        lyrics_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.lyrics_text.bind("<Double-Button-1>", self.word_lookup)
        self.lyrics_text.bind("<Button-3>", self.show_context_menu)
        
        # Chords
        chords_frame = ttk.LabelFrame(content_frame, text="Chords")
        chords_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.chords_text = tk.Text(chords_frame, wrap=tk.WORD, font=("Courier", self.text_size), width=30)
        chords_scroll = ttk.Scrollbar(chords_frame, command=self.chords_text.yview)
        self.chords_text.config(yscrollcommand=chords_scroll.set)
        
        self.chords_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        chords_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.chords_text.bind("<Double-Button-1>", self.show_chord_info)
        self.chords_text.bind("<KeyRelease>", self.validate_chords)
        self.chords_text.bind("<KeyRelease>", self.update_chord_diagrams, add='+')
        self.chords_text.bind("<KeyRelease>", self.store_original_chords, add='+')
        
        # Chord selector buttons
        chord_buttons_frame = ttk.Frame(chords_frame)
        chord_buttons_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(chord_buttons_frame, text="Insert Chord", command=self.show_chord_selector).pack(side=tk.LEFT, padx=2)
        ttk.Button(chord_buttons_frame, text="Clear Invalid", command=self.clear_invalid_chords).pack(side=tk.LEFT, padx=2)
        
        # Chord diagrams panel
        diagrams_frame = ttk.LabelFrame(chords_frame, text="Chord Diagrams")
        diagrams_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Scrollable frame for diagrams
        self.diagrams_canvas = tk.Canvas(diagrams_frame, height=150, bg='white')
        diagrams_scroll = ttk.Scrollbar(diagrams_frame, orient=tk.HORIZONTAL, command=self.diagrams_canvas.xview)
        self.diagrams_canvas.configure(xscrollcommand=diagrams_scroll.set)
        
        self.diagrams_canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        diagrams_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Frame inside canvas for diagrams
        self.diagrams_inner_frame = tk.Frame(self.diagrams_canvas, bg='white')
        self.diagrams_canvas.create_window((0, 0), window=self.diagrams_inner_frame, anchor="nw")
        
        # Initial diagram update
        self.root.after(100, self.update_chord_diagrams)
        
        # Sample content
        self.lyrics_text.insert(tk.END, "[Verse 1]\nWrite your lyrics here\nDouble-click words for rhymes\n\n[Chorus]\nYour catchy chorus\nGoes here\n\n[Verse 2]\nSecond verse lyrics\nContinue your story")
        
        # Store original chords and insert sample
        sample_chords = "Verse: C Am F G\nChorus: F G Am C\nBridge: Dm G C Am\n\nDouble-click chords for info"
        self.chords_text.insert(tk.END, sample_chords)
        self.original_chords = sample_chords
        
        # Bottom buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10,0))
        
        ttk.Button(button_frame, text="Show Chord Dictionary", command=self.show_chord_dict).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Key Dictionary", command=self.show_key_dictionary).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Chord+Lyrics Arranger", command=self.show_arranger).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export Song", command=self.export_song).pack(side=tk.LEFT, padx=5)
        
    def store_original_chords(self, event=None):
        """Store current chords as original when user types (but not during transpose)"""
        # Only store if we're not currently transposing
        if hasattr(self, '_transposing') and self._transposing:
            return
        
        # Store current chords as original
        current_chords = self.chords_text.get(1.0, tk.END).strip()
        if current_chords and current_chords != self.original_chords:
            self.original_chords = current_chords
    
    def on_key_change(self, event=None):
        """Handle key change - transpose chords to new key"""
        new_key = self.key_var.get()
        
        # Store original chords if not already stored
        if not self.original_chords:
            self.original_chords = self.chords_text.get(1.0, tk.END)
        
        # Calculate semitone difference between keys
        chromatic = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        
        # Handle minor keys
        if new_key.endswith('m'):
            new_root = new_key[:-1]
        else:
            new_root = new_key
            
        if self.current_key.endswith('m'):
            old_root = self.current_key[:-1]
        else:
            old_root = self.current_key
        
        # Convert flats to sharps for calculation
        flat_to_sharp = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}
        new_root = flat_to_sharp.get(new_root, new_root)
        old_root = flat_to_sharp.get(old_root, old_root)
        
        try:
            old_pos = chromatic.index(old_root)
            new_pos = chromatic.index(new_root)
            steps = (new_pos - old_pos) % 12
            
            # Reset transpose steps and apply key change
            self.transpose_steps = 0
            self.transpose_label.config(text="Steps: 0")
            
            # Apply key change to chords
            self.transpose_chords_by_steps(steps)
            self.current_key = new_key
            
        except ValueError:
            pass  # Invalid key, ignore
    
    def reset_transpose(self):
        """Reset to original chords and key"""
        if self.original_chords:
            self.chords_text.delete(1.0, tk.END)
            self.chords_text.insert(1.0, self.original_chords)
        
        self.transpose_steps = 0
        self.transpose_label.config(text="Steps: 0")
        self.update_chord_diagrams()
        messagebox.showinfo("Reset", "Chords reset to original key!")
    
    def transpose(self, steps):
        self.transpose_steps += steps
        if abs(self.transpose_steps) > 8:
            messagebox.showwarning("Transpose Limit", "Maximum 8 steps in each direction")
            self.transpose_steps -= steps
            return
            
        self.transpose_label.config(text=f"Steps: {self.transpose_steps}")
        self.transpose_chords_by_steps(steps)
        messagebox.showinfo("Transpose", f"Transposed {steps} steps (Total: {self.transpose_steps})")
    
    def transpose_chords_by_steps(self, steps):
        """Transpose chords by given steps"""
        self._transposing = True  # Flag to prevent storing during transpose
        
        chord_content = self.chords_text.get(1.0, tk.END)
        lines = chord_content.split('\n')
        
        new_content = []
        for line in lines:
            new_line = line
            import re
            chord_pattern = r'\b([A-G][#b]?(?:maj|min|m|dim|aug|sus|add)?[0-9]*)\b'
            
            def transpose_match(match):
                chord = match.group(1)
                return self.transpose_chord_clean(chord, steps)
            
            new_line = re.sub(chord_pattern, transpose_match, line)
            new_content.append(new_line)
        
        self.chords_text.delete(1.0, tk.END)
        self.chords_text.insert(1.0, '\n'.join(new_content))
        self.update_chord_diagrams()
        
        self._transposing = False  # Reset flag
    
    def transpose_chord_clean(self, chord, steps):
        """Clean transpose without accumulating sharps"""
        chromatic = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        
        # Extract root note and chord type
        root = chord[0]
        if len(chord) > 1 and chord[1] in ['#', 'b']:
            root = chord[:2]
            chord_type = chord[2:]
        else:
            chord_type = chord[1:]
        
        # Convert flats to sharps for consistent calculation
        flat_to_sharp = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}
        root = flat_to_sharp.get(root, root)
        
        try:
            current_pos = chromatic.index(root)
            new_pos = (current_pos + steps) % 12
            new_root = chromatic[new_pos]
            return new_root + chord_type
        except ValueError:
            return chord
    
    def change_text_size(self, delta):
        self.text_size += delta
        if self.text_size < 8:
            self.text_size = 8
        elif self.text_size > 24:
            self.text_size = 24
            
        self.lyrics_text.config(font=("Arial", self.text_size))
        self.chords_text.config(font=("Courier", self.text_size))
        
    def word_lookup(self, event):
        try:
            index = self.lyrics_text.index(tk.CURRENT)
            line_start = self.lyrics_text.index(f"{index} wordstart")
            line_end = self.lyrics_text.index(f"{index} wordend")
            word = self.lyrics_text.get(line_start, line_end).strip().lower()
            
            if word:
                self.show_word_info(word)
        except:
            pass
    
    def show_word_info(self, word):
        info_window = tk.Toplevel(self.root)
        info_window.title(f"Word Info: {word.title()}")
        info_window.geometry("600x500")
        
        notebook = ttk.Notebook(info_window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Rhymes tab
        rhymes_frame = ttk.Frame(notebook)
        notebook.add(rhymes_frame, text="Rhymes")
        
        rhymes_text = tk.Text(rhymes_frame, wrap=tk.WORD, font=("Arial", 11))
        rhymes_scroll = ttk.Scrollbar(rhymes_frame, command=rhymes_text.yview)
        rhymes_text.config(yscrollcommand=rhymes_scroll.set)
        
        rhymes_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        rhymes_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Get rhymes from comprehensive database
        rhymes = find_rhymes(word)
        if rhymes:
            rhymes_text.insert(tk.END, f"Rhymes for '{word}':\n\n")
            for i, rhyme in enumerate(rhymes, 1):
                rhymes_text.insert(tk.END, f"{i:2d}. {rhyme}\n")
        else:
            # Try to find similar words
            similar = search_rhymes(word)
            if similar:
                rhymes_text.insert(tk.END, f"No exact rhymes found for '{word}'.\n\nSimilar words with rhymes:\n\n")
                for similar_word in similar:
                    rhymes_text.insert(tk.END, f"• {similar_word}\n")
            else:
                rhymes_text.insert(tk.END, f"No rhymes found for '{word}'.\n\nTry breaking the word into syllables or use a different word!")
        
        # Synonyms tab
        synonyms_frame = ttk.Frame(notebook)
        notebook.add(synonyms_frame, text="Synonyms")
        
        synonyms_text = tk.Text(synonyms_frame, wrap=tk.WORD, font=("Arial", 11))
        synonyms_scroll = ttk.Scrollbar(synonyms_frame, command=synonyms_text.yview)
        synonyms_text.config(yscrollcommand=synonyms_scroll.set)
        
        synonyms_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        synonyms_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Get synonyms from comprehensive database
        synonyms = find_synonyms(word)
        if synonyms:
            synonyms_text.insert(tk.END, f"Synonyms for '{word}':\n\n")
            for i, synonym in enumerate(synonyms, 1):
                synonyms_text.insert(tk.END, f"{i:2d}. {synonym}\n")
        else:
            # Try to find similar words
            similar = search_synonyms(word)
            if similar:
                synonyms_text.insert(tk.END, f"No exact synonyms found for '{word}'.\n\nSimilar words with synonyms:\n\n")
                for similar_word in similar:
                    synonyms_text.insert(tk.END, f"• {similar_word}\n")
            else:
                synonyms_text.insert(tk.END, f"No synonyms found for '{word}'.\n\nTry a more common word or check spelling!")
        
        # Add buttons
        button_frame = ttk.Frame(info_window)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(button_frame, text="Insert at Cursor", 
                  command=lambda: self.insert_word_at_cursor(word)).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Online Dictionary", 
                  command=lambda: webbrowser.open(f"https://dictionary.com/browse/{word}")).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Close", 
                  command=info_window.destroy).pack(side=tk.RIGHT, padx=5)
    
    def show_context_menu(self, event):
        try:
            # Get selected word or word at cursor
            try:
                word = self.lyrics_text.selection_get().strip().lower()
            except tk.TclError:
                # No selection, get word at cursor
                index = self.lyrics_text.index(tk.CURRENT)
                line_start = self.lyrics_text.index(f"{index} wordstart")
                line_end = self.lyrics_text.index(f"{index} wordend")
                word = self.lyrics_text.get(line_start, line_end).strip().lower()
            
            if word:
                menu = tk.Menu(self.root, tearoff=0)
                menu.add_command(label=f"Find Rhymes for '{word}'", 
                               command=lambda: self.show_word_info(word))
                menu.add_command(label=f"Find Synonyms for '{word}'", 
                               command=lambda: self.show_word_info(word))
                menu.add_separator()
                menu.add_command(label="Online Dictionary", 
                               command=lambda: webbrowser.open(f"https://dictionary.com/browse/{word}"))
                menu.tk_popup(event.x_root, event.y_root)
        except:
            pass
    
    def update_chord_diagrams(self, event=None):
        """Update the chord diagrams panel with all chords found in the song"""
        # Clear existing diagrams
        for widget in self.diagrams_inner_frame.winfo_children():
            widget.destroy()
        
        # Get all chords from the text
        chord_content = self.chords_text.get(1.0, tk.END)
        import re
        chord_pattern = r'\b([A-G][#b]?(?:maj|min|m|dim|aug|sus|add)?[0-9]*)\b'
        
        found_chords = []
        for match in re.finditer(chord_pattern, chord_content):
            chord = match.group(1)
            if chord in CHORD_SHAPES and chord not in found_chords:
                found_chords.append(chord)
        
        # Create mini chord diagrams
        for i, chord in enumerate(found_chords):
            chord_frame = tk.Frame(self.diagrams_inner_frame, bg='white', relief=tk.RAISED, bd=1)
            chord_frame.pack(side=tk.LEFT, padx=5, pady=5)
            
            # Chord name
            chord_label = tk.Label(chord_frame, text=chord, font=("Arial", 10, "bold"), bg='white')
            chord_label.pack(pady=2)
            
            # Mini diagram
            mini_canvas = tk.Canvas(chord_frame, width=80, height=100, bg='white', highlightthickness=0)
            mini_canvas.pack(pady=2)
            
            self.draw_mini_chord_diagram(mini_canvas, CHORD_SHAPES[chord][0])
            
            # Fingering
            fingering_label = tk.Label(chord_frame, text=CHORD_SHAPES[chord][0], 
                                     font=("Courier", 8), bg='white')
            fingering_label.pack(pady=2)
            
            # Click to show full diagram
            def show_full_diagram(c=chord):
                ChordDiagramWindow(self.root, c)
            
            chord_frame.bind("<Button-1>", lambda e, c=chord: ChordDiagramWindow(self.root, c))
            chord_label.bind("<Button-1>", lambda e, c=chord: ChordDiagramWindow(self.root, c))
            mini_canvas.bind("<Button-1>", lambda e, c=chord: ChordDiagramWindow(self.root, c))
            fingering_label.bind("<Button-1>", lambda e, c=chord: ChordDiagramWindow(self.root, c))
        
        # Update scroll region
        self.diagrams_inner_frame.update_idletasks()
        self.diagrams_canvas.configure(scrollregion=self.diagrams_canvas.bbox("all"))
        
        # Show message if no chords found
        if not found_chords:
            no_chords_label = tk.Label(self.diagrams_inner_frame, 
                                     text="No valid chords found. Type chords above to see diagrams here.",
                                     font=("Arial", 9), fg="gray", bg='white')
            no_chords_label.pack(pady=20)
    
    def draw_mini_chord_diagram(self, canvas, fingering):
        """Draw a mini chord diagram"""
        # Mini diagram dimensions
        start_x, start_y = 15, 10
        string_spacing = 10
        fret_height = 12
        num_frets = 4
        
        # Draw strings (vertical lines)
        for i in range(6):
            x = start_x + i * string_spacing
            canvas.create_line(x, start_y, x, start_y + num_frets * fret_height, 
                             width=1, fill='black')
        
        # Draw frets (horizontal lines)
        for i in range(num_frets + 1):
            y = start_y + i * fret_height
            line_width = 2 if i == 0 else 1  # Nut is thicker
            canvas.create_line(start_x, y, start_x + 5 * string_spacing, y, 
                             width=line_width, fill='black')
        
        # Draw finger positions and muted strings
        for i, fret in enumerate(fingering):
            x = start_x + i * string_spacing
            
            if fret == 'x':
                # Draw X for muted string
                canvas.create_text(x, start_y - 8, text="X", 
                                 font=("Arial", 8, "bold"), fill='red')
            elif fret == '0':
                # Draw O for open string
                canvas.create_oval(x-3, start_y-11, x+3, start_y-5, 
                                 outline='black', width=1, fill='white')
            elif fret.isdigit():
                # Draw filled circle for fretted note
                fret_num = int(fret)
                if fret_num <= num_frets:
                    y = start_y + (fret_num - 0.5) * fret_height
                    canvas.create_oval(x-4, y-4, x+4, y+4, 
                                     fill='black', outline='black')
    
    def validate_chords(self, event=None):
        """Validate chords and highlight invalid ones"""
        content = self.chords_text.get(1.0, tk.END)
        
        # Clear existing tags
        self.chords_text.tag_delete("invalid")
        self.chords_text.tag_delete("valid")
        
        # Configure tags
        self.chords_text.tag_config("invalid", background="pink", foreground="red")
        self.chords_text.tag_config("valid", background="lightgreen", foreground="darkgreen")
        
        import re
        # Find potential chord patterns
        chord_pattern = r'\b([A-G][#b]?(?:maj|min|m|dim|aug|sus|add)?[0-9]*)\b'
        
        for match in re.finditer(chord_pattern, content):
            chord = match.group(1)
            start_pos = f"1.0+{match.start()}c"
            end_pos = f"1.0+{match.end()}c"
            
            if chord in CHORD_SHAPES:
                self.chords_text.tag_add("valid", start_pos, end_pos)
            else:
                self.chords_text.tag_add("invalid", start_pos, end_pos)
    
    def clear_invalid_chords(self):
        """Remove invalid chord text"""
        content = self.chords_text.get(1.0, tk.END)
        import re
        
        # Keep only valid chords and structure text
        valid_lines = []
        for line in content.split('\n'):
            if line.strip():
                # Extract chords from line
                chord_pattern = r'\b([A-G][#b]?(?:maj|min|m|dim|aug|sus|add)?[0-9]*)\b'
                words = line.split()
                valid_words = []
                
                for word in words:
                    # Check if it's a chord
                    chord_match = re.match(chord_pattern, word)
                    if chord_match:
                        chord = chord_match.group(1)
                        if chord in CHORD_SHAPES:
                            valid_words.append(word)
                    else:
                        # Keep non-chord text (labels, etc.)
                        if any(c.isalpha() for c in word) and ':' in word:
                            valid_words.append(word)
                        elif word in ['Verse', 'Chorus', 'Bridge', 'Intro', 'Outro']:
                            valid_words.append(word)
                
                if valid_words:
                    valid_lines.append(' '.join(valid_words))
        
        self.chords_text.delete(1.0, tk.END)
        self.chords_text.insert(1.0, '\n'.join(valid_lines))
        messagebox.showinfo("Cleaned", "Invalid chords removed!")
    
    def show_chord_selector(self):
        """Show chord selector window"""
        selector_window = tk.Toplevel(self.root)
        selector_window.title("Chord Selector")
        selector_window.geometry("500x600")
        
        # Search frame
        search_frame = ttk.Frame(selector_window)
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT)
        search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=search_var)
        search_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        search_entry.bind("<KeyRelease>", lambda e: self.filter_chord_selector(chord_listbox, search_var.get()))
        
        # Category frame
        category_frame = ttk.Frame(selector_window)
        category_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.chord_filter = tk.StringVar(value="All")
        categories = ["All", "Major", "Minor", "7th", "maj7", "m7", "sus", "Power", "add9", "6th", "dim"]
        
        for cat in categories:
            ttk.Radiobutton(category_frame, text=cat, variable=self.chord_filter,
                           value=cat, command=lambda: self.filter_chord_selector(chord_listbox, search_var.get())).pack(side=tk.LEFT)
        
        # Chord list
        list_frame = ttk.Frame(selector_window)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        chord_listbox = tk.Listbox(list_frame, font=("Arial", 11))
        chord_scroll = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=chord_listbox.yview)
        chord_listbox.configure(yscrollcommand=chord_scroll.set)
        
        chord_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        chord_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Populate initial list
        self.populate_chord_selector(chord_listbox)
        
        # Buttons
        button_frame = ttk.Frame(selector_window)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        def insert_selected_chord():
            selection = chord_listbox.curselection()
            if selection:
                chord = chord_listbox.get(selection[0]).split()[0]
                self.chords_text.insert(tk.INSERT, chord + " ")
                selector_window.destroy()
        
        def show_selected_diagram():
            selection = chord_listbox.curselection()
            if selection:
                chord = chord_listbox.get(selection[0]).split()[0]
                ChordDiagramWindow(selector_window, chord)
        
        ttk.Button(button_frame, text="Insert Chord", command=insert_selected_chord).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Show Diagram", command=show_selected_diagram).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Close", command=selector_window.destroy).pack(side=tk.RIGHT, padx=5)
        
        # Double-click to insert
        chord_listbox.bind("<Double-Button-1>", lambda e: insert_selected_chord())
    
    def populate_chord_selector(self, listbox):
        """Populate chord selector with all chords"""
        listbox.delete(0, tk.END)
        for chord in sorted(CHORD_SHAPES.keys()):
            shapes = CHORD_SHAPES[chord]
            listbox.insert(tk.END, f"{chord} - {shapes[0]}")
    
    def filter_chord_selector(self, listbox, search_term=""):
        """Filter chord selector based on category and search"""
        listbox.delete(0, tk.END)
        category = self.chord_filter.get()
        search_term = search_term.lower()
        
        for chord in sorted(CHORD_SHAPES.keys()):
            # Category filter
            if category != "All":
                chord_lower = chord.lower()
                if category == "Major" and any(x in chord_lower for x in ['m', '7', 'sus', 'dim', 'add', '6']):
                    continue
                elif category == "Minor" and 'm' not in chord_lower:
                    continue
                elif category == "7th" and '7' in chord and 'maj7' not in chord_lower and 'm7' not in chord_lower:
                    pass
                elif category == "7th" and '7' not in chord:
                    continue
                elif category == "maj7" and 'maj7' not in chord_lower:
                    continue
                elif category == "m7" and 'm7' not in chord_lower:
                    continue
                elif category == "sus" and 'sus' not in chord_lower:
                    continue
                elif category == "Power" and '5' not in chord:
                    continue
                elif category == "add9" and 'add9' not in chord_lower:
                    continue
                elif category == "6th" and '6' not in chord:
                    continue
                elif category == "dim" and 'dim' not in chord_lower:
                    continue
            
            # Search filter
            if search_term and search_term not in chord.lower():
                continue
            
            shapes = CHORD_SHAPES[chord]
            listbox.insert(tk.END, f"{chord} - {shapes[0]}")
    
    def show_key_dictionary(self):
        """Show key dictionary window with all major and minor scales"""
        key_window = tk.Toplevel(self.root)
        key_window.title("Key Dictionary - Scales & Chords")
        key_window.geometry("700x600")
        
        # Key selection frame
        selection_frame = ttk.Frame(key_window)
        selection_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(selection_frame, text="Select Key:", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        
        # Key dropdown
        self.selected_key = tk.StringVar(value="C")
        key_combo = ttk.Combobox(selection_frame, textvariable=self.selected_key, width=8)
        
        # Populate with all keys
        all_keys = get_all_major_keys() + get_all_minor_keys()
        key_combo['values'] = sorted(all_keys)
        key_combo.pack(side=tk.LEFT, padx=10)
        key_combo.bind("<<ComboboxSelected>>", lambda e: self.update_key_display(key_info_text))
        
        # Key type buttons
        ttk.Button(selection_frame, text="Major Keys", 
                  command=lambda: self.filter_keys(key_combo, "major")).pack(side=tk.LEFT, padx=5)
        ttk.Button(selection_frame, text="Minor Keys", 
                  command=lambda: self.filter_keys(key_combo, "minor")).pack(side=tk.LEFT, padx=5)
        ttk.Button(selection_frame, text="All Keys", 
                  command=lambda: self.filter_keys(key_combo, "all")).pack(side=tk.LEFT, padx=5)
        
        # Key information display
        info_frame = ttk.Frame(key_window)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        key_info_text = tk.Text(info_frame, wrap=tk.WORD, font=("Courier", 11))
        info_scroll = ttk.Scrollbar(info_frame, orient=tk.VERTICAL, command=key_info_text.yview)
        key_info_text.configure(yscrollcommand=info_scroll.set)
        
        key_info_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        info_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Buttons frame
        buttons_frame = ttk.Frame(key_window)
        buttons_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(buttons_frame, text="Insert Chords to Song", 
                  command=lambda: self.insert_key_chords()).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Show Relative Key", 
                  command=lambda: self.show_relative_key()).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Close", 
                  command=key_window.destroy).pack(side=tk.RIGHT, padx=5)
        
        # Initial display
        self.key_info_widget = key_info_text
        self.update_key_display(key_info_text)
    
    def filter_keys(self, combo, key_type):
        """Filter keys by type"""
        if key_type == "major":
            keys = get_all_major_keys()
        elif key_type == "minor":
            keys = get_all_minor_keys()
        else:
            keys = get_all_major_keys() + get_all_minor_keys()
        
        combo['values'] = sorted(keys)
        if keys:
            combo.set(keys[0])
            self.selected_key.set(keys[0])
            self.update_key_display(self.key_info_widget)
    
    def update_key_display(self, text_widget):
        """Update the key information display"""
        key = self.selected_key.get()
        key_info = get_key_info(key)
        
        text_widget.delete(1.0, tk.END)
        
        if key_info:
            is_major = not key.endswith('m')
            key_type = "Major" if is_major else "Minor"
            
            # Header
            text_widget.insert(tk.END, f"═══════════════════════════════════════\n")
            text_widget.insert(tk.END, f"           {key} {key_type} Scale\n")
            text_widget.insert(tk.END, f"═══════════════════════════════════════\n\n")
            
            # Scale notes
            text_widget.insert(tk.END, f"SCALE NOTES:\n")
            text_widget.insert(tk.END, f"─────────────────────────────────────\n")
            notes_line = "  ".join(f"{i+1}.{note}" for i, note in enumerate(key_info['notes']))
            text_widget.insert(tk.END, f"{notes_line}\n\n")
            
            # Chords in key
            text_widget.insert(tk.END, f"CHORDS IN KEY:\n")
            text_widget.insert(tk.END, f"─────────────────────────────────────\n")
            for i, (chord, function) in enumerate(zip(key_info['chords'], key_info['chord_functions'])):
                text_widget.insert(tk.END, f"  {function:<4} = {chord}\n")
            
            text_widget.insert(tk.END, f"\nCHORD PROGRESSION:\n")
            text_widget.insert(tk.END, f"─────────────────────────────────────\n")
            chord_line = " - ".join(key_info['chords'])
            text_widget.insert(tk.END, f"{chord_line}\n\n")
            
            # Common progressions
            text_widget.insert(tk.END, f"COMMON PROGRESSIONS:\n")
            text_widget.insert(tk.END, f"─────────────────────────────────────\n")
            
            if is_major:
                chords = key_info['chords']
                text_widget.insert(tk.END, f"Pop:        {chords[0]} - {chords[5]} - {chords[3]} - {chords[4]}\n")
                text_widget.insert(tk.END, f"Classic:    {chords[0]} - {chords[3]} - {chords[4]} - {chords[0]}\n")
                text_widget.insert(tk.END, f"Jazz:       {chords[0]} - {chords[5]} - {chords[1]} - {chords[4]}\n")
                text_widget.insert(tk.END, f"Folk:       {chords[0]} - {chords[5]} - {chords[4]} - {chords[0]}\n")
            else:
                chords = key_info['chords']
                text_widget.insert(tk.END, f"Minor Pop:  {chords[0]} - {chords[5]} - {chords[2]} - {chords[6]}\n")
                text_widget.insert(tk.END, f"Sad:        {chords[0]} - {chords[3]} - {chords[5]} - {chords[6]}\n")
                text_widget.insert(tk.END, f"Dark:       {chords[0]} - {chords[1]} - {chords[2]} - {chords[0]}\n")
                text_widget.insert(tk.END, f"Emotional:  {chords[0]} - {chords[5]} - {chords[3]} - {chords[6]}\n")
            
            # Relative key info
            text_widget.insert(tk.END, f"\nRELATIVE KEY:\n")
            text_widget.insert(tk.END, f"─────────────────────────────────────\n")
            if is_major:
                relative = get_relative_minor(key)
                text_widget.insert(tk.END, f"Relative Minor: {relative}\n")
            else:
                relative = get_relative_major(key)
                text_widget.insert(tk.END, f"Relative Major: {relative}\n")
            
            text_widget.insert(tk.END, f"(Same notes, different starting point)\n\n")
            
        else:
            text_widget.insert(tk.END, f"Key '{key}' not found in database.")
    
    def insert_key_chords(self):
        """Insert the current key's chords into the chord area"""
        key = self.selected_key.get()
        key_info = get_key_info(key)
        
        if key_info:
            chord_line = f"\n{key} Key: " + " - ".join(key_info['chords']) + "\n"
            self.chords_text.insert(tk.INSERT, chord_line)
            messagebox.showinfo("Inserted", f"Chords for {key} key inserted!")
    
    def show_relative_key(self):
        """Show the relative key information"""
        key = self.selected_key.get()
        is_major = not key.endswith('m')
        
        if is_major:
            relative = get_relative_minor(key)
        else:
            relative = get_relative_major(key)
        
        if relative:
            self.selected_key.set(relative)
            self.update_key_display(self.key_info_widget)
    
    def insert_word_at_cursor(self, word):
        try:
            self.lyrics_text.insert(tk.INSERT, word)
        except:
            pass
            
    def show_chord_info(self, event):
        try:
            index = self.chords_text.index(tk.CURRENT)
            line_start = self.chords_text.index(f"{index} wordstart")
            line_end = self.chords_text.index(f"{index} wordend")
            chord = self.chords_text.get(line_start, line_end).strip()
            
            if chord in CHORD_SHAPES:
                ChordDiagramWindow(self.root, chord)
        except:
            pass
            
    def show_chord_dict(self):
        dict_window = tk.Toplevel(self.root)
        dict_window.title("Chord Dictionary")
        dict_window.geometry("400x500")
        
        ttk.Label(dict_window, text="Double-click a chord to see diagram:").pack(pady=10)
        
        listbox = tk.Listbox(dict_window, font=("Courier", 10))
        listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for chord, shapes in CHORD_SHAPES.items():
            listbox.insert(tk.END, f"{chord}: {shapes[0]}")
        
        def show_selected_chord(event):
            selection = listbox.curselection()
            if selection:
                chord_line = listbox.get(selection[0])
                chord_name = chord_line.split(':')[0]
                ChordDiagramWindow(dict_window, chord_name)
        
        listbox.bind("<Double-Button-1>", show_selected_chord)
            
    def new_project(self):
        """Create new project"""
        if messagebox.askyesno("New Project", "Clear current project and start new?"):
            self.lyrics_text.delete(1.0, tk.END)
            self.chords_text.delete(1.0, tk.END)
            self.title_entry.delete(0, tk.END)
            self.artist_entry.delete(0, tk.END)
            self.bpm_entry.delete(0, tk.END)
            self.transpose_steps = 0
            self.transpose_label.config(text="Steps: 0")
            self.current_project_file = None
            self.update_title()
    
    def open_project(self):
        """Open project from file"""
        filename = filedialog.askopenfilename(
            title="Open Project",
            filetypes=[("Songwriting Project", "*.swp"), ("JSON files", "*.json"), ("All files", "*.*")],
            defaultextension=".swp"
        )
        if filename:
            try:
                with open(filename, 'r') as f:
                    project_data = json.load(f)
                
                # Load project data
                self.title_entry.delete(0, tk.END)
                self.title_entry.insert(0, project_data.get('title', ''))
                self.artist_entry.delete(0, tk.END)
                self.artist_entry.insert(0, project_data.get('artist', ''))
                self.bpm_entry.delete(0, tk.END)
                self.bpm_entry.insert(0, project_data.get('bpm', ''))
                
                self.key_var.set(project_data.get('key', 'C'))
                self.time_sig_var.set(project_data.get('time_signature', '4/4'))
                
                self.lyrics_text.delete(1.0, tk.END)
                self.lyrics_text.insert(1.0, project_data.get('lyrics', ''))
                self.chords_text.delete(1.0, tk.END)
                self.chords_text.insert(1.0, project_data.get('chords', ''))
                
                self.transpose_steps = project_data.get('transpose_steps', 0)
                self.transpose_label.config(text=f"Steps: {self.transpose_steps}")
                
                self.current_project_file = filename
                self.update_title()
                self.update_chord_diagrams()
                
                messagebox.showinfo("Success", f"Project loaded from {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Could not open project: {e}")
    
    def save_project(self):
        """Save current project"""
        if self.current_project_file:
            self._save_to_file(self.current_project_file)
        else:
            self.save_project_as()
    
    def save_project_as(self):
        """Save project with new filename"""
        filename = filedialog.asksaveasfilename(
            title="Save Project As",
            defaultextension=".swp",
            filetypes=[("Songwriting Project", "*.swp"), ("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            self._save_to_file(filename)
            self.current_project_file = filename
            self.update_title()
    
    def _save_to_file(self, filename):
        """Save project data to file"""
        try:
            project_data = {
                'title': self.title_entry.get(),
                'artist': self.artist_entry.get(),
                'bpm': self.bpm_entry.get(),
                'key': self.key_var.get(),
                'time_signature': self.time_sig_var.get(),
                'transpose_steps': self.transpose_steps,
                'lyrics': self.lyrics_text.get(1.0, tk.END),
                'chords': self.chords_text.get(1.0, tk.END),
                'created_with': 'Professional Songwriting App v1.0',
                'saved_at': str(tk.datetime.datetime.now())
            }
            
            with open(filename, 'w') as f:
                json.dump(project_data, f, indent=2)
            
            messagebox.showinfo("Success", f"Project saved to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save project: {e}")
    
    def update_title(self):
        """Update window title with current project"""
        title = "Professional Songwriting App"
        if self.current_project_file:
            import os
            filename = os.path.basename(self.current_project_file)
            title += f" - {filename}"
        elif self.title_entry.get():
            title += f" - {self.title_entry.get()}"
        self.root.title(title)
    
    def new_song(self):
        if messagebox.askyesno("New Song", "Clear current song?"):
            self.lyrics_text.delete(1.0, tk.END)
            self.chords_text.delete(1.0, tk.END)
            
    def save_song(self):
        filename = filedialog.asksaveasfilename(defaultextension=".txt")
        if filename:
            with open(filename, 'w') as f:
                f.write("LYRICS:\n")
                f.write(self.lyrics_text.get(1.0, tk.END))
                f.write("\nCHORDS:\n")
                f.write(self.chords_text.get(1.0, tk.END))
            messagebox.showinfo("Saved", f"Song saved to {filename}")
            
    def show_arranger(self):
        arranger_window = tk.Toplevel(self.root)
        arranger_window.title("Chord + Lyrics Arranger")
        arranger_window.geometry("800x600")
        
        # Instructions
        ttk.Label(arranger_window, text="Arrange chords above lyrics. Use spaces to align chords with words.").pack(pady=5)
        
        # Toolbar
        toolbar = ttk.Frame(arranger_window)
        toolbar.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(toolbar, text="Add Chord Line", command=lambda: self.add_chord_line(arrangement_text)).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="Add Lyric Line", command=lambda: self.add_lyric_line(arrangement_text)).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="Copy to Main", command=lambda: self.copy_arrangement(arrangement_text)).pack(side=tk.LEFT, padx=5)
        
        # Arrangement area
        frame = ttk.Frame(arranger_window)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        arrangement_text = tk.Text(frame, wrap=tk.NONE, font=("Courier", self.text_size))
        h_scroll = ttk.Scrollbar(frame, orient=tk.HORIZONTAL, command=arrangement_text.xview)
        v_scroll = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=arrangement_text.yview)
        arrangement_text.config(xscrollcommand=h_scroll.set, yscrollcommand=v_scroll.set)
        
        arrangement_text.grid(row=0, column=0, sticky="nsew")
        h_scroll.grid(row=1, column=0, sticky="ew")
        v_scroll.grid(row=0, column=1, sticky="ns")
        
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(0, weight=1)
        
        # Sample arrangement
        sample = """C           Am          F           G
Amazing     grace how    sweet the   sound
C           Am          F           G
That saved  a wretch   like        me

Dm          G           C           Am
I once was  lost but    now I'm     found
F           G           C
Was blind   but now I   see"""
        
        arrangement_text.insert(tk.END, sample)
        
    def add_chord_line(self, text_widget):
        text_widget.insert(tk.INSERT, "\nC           Am          F           G\n")
        
    def add_lyric_line(self, text_widget):
        text_widget.insert(tk.INSERT, "Your lyrics here with    proper      spacing\n")
        
    def copy_arrangement(self, text_widget):
        content = text_widget.get(1.0, tk.END)
        self.lyrics_text.delete(1.0, tk.END)
        self.lyrics_text.insert(1.0, content)
        messagebox.showinfo("Copied", "Arrangement copied to main lyrics area!")
        
    def export_word(self):
        """Export song to Word document"""
        filename = filedialog.asksaveasfilename(
            title="Export to Word",
            defaultextension=".docx",
            filetypes=[("Word documents", "*.docx")]
        )
        if filename:
            try:
                from docx import Document
                doc = Document()
                
                # Title and info
                title = self.title_entry.get() or "Untitled Song"
                doc.add_heading(title, 0)
                
                info_para = doc.add_paragraph()
                if self.artist_entry.get():
                    info_para.add_run(f"Artist: {self.artist_entry.get()}\n").bold = True
                if self.bpm_entry.get():
                    info_para.add_run(f"BPM: {self.bpm_entry.get()}\n").bold = True
                info_para.add_run(f"Key: {self.key_var.get()}\n").bold = True
                info_para.add_run(f"Time Signature: {self.time_sig_var.get()}\n").bold = True
                
                # Lyrics
                doc.add_heading('Lyrics', level=1)
                lyrics = self.lyrics_text.get(1.0, tk.END).strip()
                if lyrics:
                    doc.add_paragraph(lyrics)
                
                # Chords
                doc.add_heading('Chord Progression', level=1)
                chords = self.chords_text.get(1.0, tk.END).strip()
                if chords:
                    chord_para = doc.add_paragraph()
                    chord_para.add_run(chords)
                    chord_para.style.font.name = 'Courier New'
                
                doc.save(filename)
                messagebox.showinfo("Export Complete", f"Song exported to {filename}")
            except ImportError:
                messagebox.showerror("Export Error", "python-docx not installed. Install with: pip install python-docx")
            except Exception as e:
                messagebox.showerror("Export Error", f"Could not export to Word: {e}")
    
    def export_pdf(self):
        """Export song to PDF"""
        filename = filedialog.asksaveasfilename(
            title="Export to PDF",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")]
        )
        if filename:
            try:
                from reportlab.pdfgen import canvas
                from reportlab.lib.pagesizes import letter
                
                c = canvas.Canvas(filename, pagesize=letter)
                width, height = letter
                y = height - 50
                
                # Title
                title = self.title_entry.get() or "Untitled Song"
                c.setFont("Helvetica-Bold", 16)
                c.drawString(50, y, title)
                y -= 30
                
                # Song info
                c.setFont("Helvetica", 10)
                if self.artist_entry.get():
                    c.drawString(50, y, f"Artist: {self.artist_entry.get()}")
                    y -= 15
                c.drawString(50, y, f"Key: {self.key_var.get()}")
                y -= 15
                if self.bpm_entry.get():
                    c.drawString(50, y, f"BPM: {self.bpm_entry.get()}")
                    y -= 15
                c.drawString(50, y, f"Time Signature: {self.time_sig_var.get()}")
                y -= 30
                
                # Lyrics
                c.setFont("Helvetica-Bold", 12)
                c.drawString(50, y, "Lyrics:")
                y -= 20
                
                c.setFont("Helvetica", 10)
                lyrics = self.lyrics_text.get(1.0, tk.END).strip().split('\n')
                for line in lyrics:
                    if y < 50:
                        c.showPage()
                        y = height - 50
                    c.drawString(50, y, line)
                    y -= 15
                
                y -= 20
                
                # Chords
                c.setFont("Helvetica-Bold", 12)
                c.drawString(50, y, "Chords:")
                y -= 20
                
                c.setFont("Courier", 9)
                chords = self.chords_text.get(1.0, tk.END).strip().split('\n')
                for line in chords:
                    if y < 50:
                        c.showPage()
                        y = height - 50
                    c.drawString(50, y, line)
                    y -= 12
                
                c.save()
                messagebox.showinfo("Export Complete", f"Song exported to {filename}")
            except ImportError:
                messagebox.showerror("Export Error", "reportlab not installed. Install with: pip install reportlab")
            except Exception as e:
                messagebox.showerror("Export Error", f"Could not export to PDF: {e}")
    
    def export_song(self):
        """Simple export demo"""
        messagebox.showinfo("Export", "Use File menu for Word/PDF export options!")

if __name__ == "__main__":
    root = tk.Tk()
    app = SongwritingApp(root)
    root.mainloop()
