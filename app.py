"""
Open Days Slide Generator - Desktop Application
Main UI using Tkinter
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
from pathlib import Path

# Import our modules
import config
from parser import parse_csv
from transform import transform_data
from render import render_slides


class OpenDaysApp:
    """Main application window"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Open Dagen Slide Generator")
        self.root.geometry("600x580")  # Iets hoger voor extra checkbox
        self.root.resizable(False, False)
        
        # Variables
        self.csv_path = tk.StringVar()
        self.output_folder = tk.StringVar(value=str(Path.home() / "Desktop"))
        self.generate_landscape = tk.BooleanVar(value=config.UI_DEFAULTS['generate_landscape'])
        self.generate_portrait = tk.BooleanVar(value=config.UI_DEFAULTS['generate_portrait'])
        self.auto_overflow = tk.BooleanVar(value=True)  # Standaard aan: maak automatisch extra slides
        self.max_items = tk.IntVar(value=config.UI_DEFAULTS['max_items_per_slide'])
        self.status_text = tk.StringVar(value="Klaar om te beginnen")
        
        # Build UI
        self._create_widgets()
    
    def _create_widgets(self):
        """Create all UI widgets"""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="Open Dagen Slide Generator",
            font=('Arial', 16, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # CSV File Selection
        row = 1
        ttk.Label(main_frame, text="CSV Bestand:", font=('Arial', 10, 'bold')).grid(
            row=row, column=0, sticky=tk.W, pady=5
        )
        
        ttk.Entry(main_frame, textvariable=self.csv_path, width=50).grid(
            row=row+1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5
        )
        
        ttk.Button(main_frame, text="Selecteer...", command=self._select_csv).grid(
            row=row+1, column=2, padx=(5, 0), pady=5
        )
        
        # Output Folder Selection
        row += 2
        ttk.Label(main_frame, text="Output Map:", font=('Arial', 10, 'bold')).grid(
            row=row, column=0, sticky=tk.W, pady=5
        )
        
        ttk.Entry(main_frame, textvariable=self.output_folder, width=50).grid(
            row=row+1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5
        )
        
        ttk.Button(main_frame, text="Selecteer...", command=self._select_output).grid(
            row=row+1, column=2, padx=(5, 0), pady=5
        )
        
        # Options Section
        row += 2
        ttk.Separator(main_frame, orient='horizontal').grid(
            row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=15
        )
        
        row += 1
        ttk.Label(main_frame, text="Opties:", font=('Arial', 10, 'bold')).grid(
            row=row, column=0, sticky=tk.W, pady=5
        )
        
        # Checkboxes
        row += 1
        ttk.Checkbutton(
            main_frame, 
            text="Genereer landscape slides (1920×1080)", 
            variable=self.generate_landscape
        ).grid(row=row, column=0, columnspan=3, sticky=tk.W, pady=3)
        
        row += 1
        ttk.Checkbutton(
            main_frame, 
            text="Genereer portrait slides (1080×1920)", 
            variable=self.generate_portrait
        ).grid(row=row, column=0, columnspan=3, sticky=tk.W, pady=3)
        
        row += 1
        ttk.Checkbutton(
            main_frame, 
            text="Automatisch extra slides maken voor overflow items", 
            variable=self.auto_overflow
        ).grid(row=row, column=0, columnspan=3, sticky=tk.W, pady=3)
        
        # Max items per slide
        row += 1
        ttk.Label(main_frame, text="Max items per slide:").grid(
            row=row, column=0, sticky=tk.W, pady=(10, 5)
        )
        
        items_spinbox = ttk.Spinbox(
            main_frame, 
            from_=5, 
            to=20, 
            textvariable=self.max_items,
            width=10
        )
        items_spinbox.grid(row=row, column=1, sticky=tk.W, pady=(10, 5))
        
        # Generate Button
        row += 1
        ttk.Separator(main_frame, orient='horizontal').grid(
            row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=15
        )
        
        row += 1
        generate_btn = ttk.Button(
            main_frame, 
            text="🎨 Genereer Slides", 
            command=self._generate_slides,
            width=30
        )
        generate_btn.grid(row=row, column=0, columnspan=3, pady=10)
        
        # Status Label
        row += 1
        status_frame = ttk.Frame(main_frame, relief='sunken', borderwidth=1)
        status_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        self.status_label = ttk.Label(
            status_frame, 
            textvariable=self.status_text,
            font=('Arial', 9),
            padding=10
        )
        self.status_label.pack(fill=tk.BOTH, expand=True)
        
        # Progress bar
        row += 1
        self.progress = ttk.Progressbar(
            main_frame, 
            mode='indeterminate',
            length=400
        )
        self.progress.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Footer
        row += 1
        footer_label = ttk.Label(
            main_frame, 
            text="© 2026 - Open Dagen Slide Generator v1.0",
            font=('Arial', 8),
            foreground='gray'
        )
        footer_label.grid(row=row, column=0, columnspan=3, pady=(20, 0))
        
        # Configure grid weights
        main_frame.columnconfigure(1, weight=1)
    
    def _select_csv(self):
        """Open file dialog to select CSV"""
        # Start in user's Downloads folder or Documents if Downloads doesn't exist
        initial_dir = str(Path.home() / "Downloads")
        if not os.path.exists(initial_dir):
            initial_dir = str(Path.home() / "Documents")
        
        filename = filedialog.askopenfilename(
            title="Selecteer CSV bestand",
            initialdir=initial_dir,
            filetypes=[
                ("CSV bestanden", "*.csv"),
                ("Alle bestanden", "*.*")
            ]
        )
        if filename:
            self.csv_path.set(filename)
    
    def _select_output(self):
        """Open folder dialog to select output directory"""
        folder = filedialog.askdirectory(
            title="Selecteer output map",
            initialdir=self.output_folder.get()
        )
        if folder:
            self.output_folder.set(folder)
    
    def _validate_inputs(self) -> bool:
        """Validate user inputs before processing"""
        if not self.csv_path.get():
            messagebox.showerror("Error", "Selecteer een CSV bestand.")
            return False
        
        if not os.path.exists(self.csv_path.get()):
            messagebox.showerror("Error", "CSV bestand bestaat niet.")
            return False
        
        if not self.output_folder.get():
            messagebox.showerror("Error", "Selecteer een output map.")
            return False
        
        if not os.path.exists(self.output_folder.get()):
            try:
                os.makedirs(self.output_folder.get())
            except:
                messagebox.showerror("Error", "Kan output map niet aanmaken.")
                return False
        
        if not self.generate_landscape.get() and not self.generate_portrait.get():
            messagebox.showerror("Error", "Selecteer minimaal één oriëntatie.")
            return False
        
        return True
    
    def _generate_slides(self):
        """Main function to generate slides"""
        if not self._validate_inputs():
            return
        
        # Run generation in separate thread to keep UI responsive
        thread = threading.Thread(target=self._generate_slides_thread)
        thread.daemon = True
        thread.start()
    
    def _generate_slides_thread(self):
        """Generate slides in background thread"""
        try:
            # Update UI
            self.status_text.set("Bezig met verwerken...")
            self.progress.start()
            
            # Step 1: Parse CSV
            self.status_text.set("Stap 1/4: CSV bestand inlezen...")
            df, source_type = parse_csv(self.csv_path.get())
            
            # Step 2: Transform data
            self.status_text.set("Stap 2/4: Data verwerken en groeperen...")
            slides_data = transform_data(df, self.max_items.get())
            
            if not slides_data:
                self._show_error("Geen geldige data gevonden in CSV bestand.")
                return
            
            # Step 3: Render slides
            self.status_text.set(f"Stap 3/4: {len(slides_data)} slides genereren...")
            generated_files = render_slides(
                slides_data,
                source_type,
                self.output_folder.get(),
                self.generate_landscape.get(),
                self.generate_portrait.get(),
                self.auto_overflow.get()
            )
            
            # Step 4: Complete
            self.status_text.set(f"✓ Klaar! {len(generated_files)} bestanden gegenereerd.")
            self.progress.stop()
            
            # Show success message
            self.root.after(0, lambda: messagebox.showinfo(
                "Succes",
                f"Slides succesvol gegenereerd!\n\n"
                f"{len(generated_files)} bestanden opgeslagen in:\n"
                f"{self.output_folder.get()}"
            ))
            
        except Exception as e:
            self._show_error(f"Fout tijdens genereren: {str(e)}")
        finally:
            self.progress.stop()
    
    def _show_error(self, message: str):
        """Show error message"""
        self.status_text.set(f"✗ Fout: {message}")
        self.root.after(0, lambda: messagebox.showerror("Error", message))


def main():
    """Main entry point"""
    root = tk.Tk()
    app = OpenDaysApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
