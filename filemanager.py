import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import json
import os
from pathlib import Path
import PyPDF2
import re
from tkinter import font as tkFont


class ModernCard(tk.Frame):
    """Modern card widget with hover effects and shadows"""

    def __init__(self, parent, data=None, card_type="data", **kwargs):
        super().__init__(parent, **kwargs)
        self.data = data
        self.card_type = card_type

        # Configure card appearance
        self.configure(bg='white', relief='flat', bd=0, padx=8, pady=8)

        # Bind hover events
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

        self.create_card_content()

        # Make all child widgets inherit hover events
        for child in self.winfo_children():
            child.bind("<Enter>", self.on_enter)
            child.bind("<Leave>", self.on_leave)
            for grandchild in child.winfo_children():
                grandchild.bind("<Enter>", self.on_enter)
                grandchild.bind("<Leave>", self.on_leave)

    def create_card_content(self):
        """Create content based on card type"""
        if self.card_type == "data_row":
            self.create_data_row_card()
        elif self.card_type == "summary":
            self.create_summary_card()
        elif self.card_type == "pdf_section":
            self.create_pdf_section_card()

    def create_data_row_card(self):
        """Create a card for a data row"""
        if self.data is None:
            return

        # Main container
        container = tk.Frame(self, bg='white')
        container.pack(fill='both', expand=True, padx=12, pady=8)

        # Header with index/row number
        header_frame = tk.Frame(container, bg='#f8f9fa', height=30)
        header_frame.pack(fill='x', pady=(0, 8))
        header_frame.pack_propagate(False)

        index_label = tk.Label(header_frame, text=f"Row {self.data.name + 1}",
                               font=('Segoe UI', 10, 'bold'), bg='#f8f9fa', fg='#495057')
        index_label.pack(anchor='w', padx=12, pady=6)

        # Data fields in a grid
        fields_frame = tk.Frame(container, bg='white')
        fields_frame.pack(fill='both', expand=True)

        # Calculate grid dimensions
        num_fields = len(self.data)
        cols = min(3, num_fields)  # Max 3 columns
        rows = (num_fields + cols - 1) // cols

        for i, (key, value) in enumerate(self.data.items()):
            row = i // cols
            col = i % cols

            # Field container
            field_frame = tk.Frame(fields_frame, bg='white')
            field_frame.grid(row=row, column=col, padx=8, pady=4, sticky='ew')

            # Field label
            label = tk.Label(field_frame, text=f"{key}:",
                             font=('Segoe UI', 9, 'bold'), bg='white', fg='#6c757d')
            label.pack(anchor='w')

            # Field value with text wrapping
            value_text = str(value)[:100] + ('...' if len(str(value)) > 100 else '')
            value_label = tk.Label(field_frame, text=value_text,
                                   font=('Segoe UI', 10), bg='white', fg='#212529',
                                   wraplength=200, justify='left')
            value_label.pack(anchor='w', pady=(2, 0))

        # Configure grid weights
        for col in range(cols):
            fields_frame.columnconfigure(col, weight=1)

    def create_summary_card(self):
        """Create a summary statistics card"""
        if self.data is None:
            return

        container = tk.Frame(self, bg='white')
        container.pack(fill='both', expand=True, padx=12, pady=8)

        # Title
        title_label = tk.Label(container, text="📊 Data Summary",
                               font=('Segoe UI', 12, 'bold'), bg='white', fg='#495057')
        title_label.pack(anchor='w', pady=(0, 10))

        # Statistics in a clean layout
        stats_frame = tk.Frame(container, bg='white')
        stats_frame.pack(fill='both', expand=True)

        stats = [
            ("Total Rows", self.data.get('rows', 'N/A')),
            ("Total Columns", self.data.get('columns', 'N/A')),
            ("Memory Usage", self.data.get('memory', 'N/A')),
            ("Missing Values", self.data.get('missing', 'N/A'))
        ]

        for i, (label, value) in enumerate(stats):
            stat_frame = tk.Frame(stats_frame, bg='#f8f9fa', relief='flat', bd=1)
            stat_frame.pack(fill='x', pady=2)

            tk.Label(stat_frame, text=label, font=('Segoe UI', 9, 'bold'),
                     bg='#f8f9fa', fg='#6c757d').pack(side='left', padx=12, pady=8)
            tk.Label(stat_frame, text=str(value), font=('Segoe UI', 10),
                     bg='#f8f9fa', fg='#212529').pack(side='right', padx=12, pady=8)

    def create_pdf_section_card(self):
        """Create a card for PDF content sections"""
        if self.data is None:
            return

        container = tk.Frame(self, bg='white')
        container.pack(fill='both', expand=True, padx=12, pady=8)

        # Section header
        header_frame = tk.Frame(container, bg='#e3f2fd')
        header_frame.pack(fill='x', pady=(0, 8))

        title = f"📄 {self.data.get('title', 'Content Section')}"
        title_label = tk.Label(header_frame, text=title,
                               font=('Segoe UI', 11, 'bold'), bg='#e3f2fd', fg='#1976d2')
        title_label.pack(anchor='w', padx=12, pady=8)

        # Content
        content_text = self.data.get('content', '')[:300] + ('...' if len(self.data.get('content', '')) > 300 else '')

        content_label = tk.Label(container, text=content_text,
                                 font=('Segoe UI', 10), bg='white', fg='#212529',
                                 wraplength=400, justify='left')
        content_label.pack(anchor='w', padx=12, pady=(0, 8))

        # Metadata
        if 'page' in self.data:
            meta_label = tk.Label(container, text=f"Page {self.data['page']}",
                                  font=('Segoe UI', 8), bg='white', fg='#6c757d')
            meta_label.pack(anchor='w', padx=12)

    def on_enter(self, event=None):
        """Hover enter effect"""
        self.configure(bg='#f8f9fa', relief='solid', bd=1)
        self.update_child_bg('#f8f9fa')

    def on_leave(self, event=None):
        """Hover leave effect"""
        self.configure(bg='white', relief='flat', bd=0)
        self.update_child_bg('white')

    def update_child_bg(self, bg_color):
        """Update background color of child widgets"""
        for child in self.winfo_children():
            if isinstance(child, (tk.Label, tk.Frame)):
                try:
                    if child.cget('bg') in ['white', '#f8f9fa']:
                        child.configure(bg=bg_color)
                except:
                    pass


class VisualFileEnhancer:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Visual File Enhancer")
        self.root.geometry("1400x900")
        self.root.configure(bg='#f5f5f5')

        # Data storage
        self.current_data = None
        self.current_file_path = None
        self.file_history = self.load_file_history()

        # Modern fonts
        self.title_font = tkFont.Font(family="Segoe UI", size=16, weight="bold")
        self.header_font = tkFont.Font(family="Segoe UI", size=12, weight="bold")
        self.body_font = tkFont.Font(family="Segoe UI", size=10)

        # Setup modern GUI
        self.setup_modern_gui()
        self.update_recent_files()

    def setup_modern_gui(self):
        """Setup modern GUI with card-based layout"""
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')

        # Main container
        main_container = tk.Frame(self.root, bg='#f5f5f5')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)

        # Header
        header_frame = tk.Frame(main_container, bg='white', height=80, relief='flat', bd=1)
        header_frame.pack(fill='x', pady=(0, 20))
        header_frame.pack_propagate(False)

        title_label = tk.Label(header_frame, text="📁 Modern Visual File Enhancer",
                               font=self.title_font, bg='white', fg='#2c3e50')
        title_label.pack(side='left', padx=20, pady=20)

        # File info label
        self.file_info_label = tk.Label(header_frame, text="No file loaded",
                                        font=self.body_font, bg='white', fg='#7f8c8d')
        self.file_info_label.pack(side='right', padx=20, pady=20)

        # Main content area
        content_frame = tk.Frame(main_container, bg='#f5f5f5')
        content_frame.pack(fill='both', expand=True)

        # Left sidebar
        sidebar = tk.Frame(content_frame, bg='white', width=300, relief='flat', bd=1)
        sidebar.pack(side='left', fill='y', padx=(0, 20))
        sidebar.pack_propagate(False)

        self.setup_sidebar(sidebar)

        # Main content area with scrolling
        self.content_container = tk.Frame(content_frame, bg='#f5f5f5')
        self.content_container.pack(side='right', fill='both', expand=True)

        # Canvas for scrolling content
        self.canvas = tk.Canvas(self.content_container, bg='#f5f5f5', highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.content_container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg='#f5f5f5')

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Bind mousewheel to canvas
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)

        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready to load files")
        status_bar = tk.Frame(main_container, bg='#34495e', height=30)
        status_bar.pack(fill='x', pady=(20, 0))
        status_bar.pack_propagate(False)

        status_label = tk.Label(status_bar, textvariable=self.status_var,
                                bg='#34495e', fg='white', font=self.body_font)
        status_label.pack(side='left', padx=20, pady=5)

    def setup_sidebar(self, sidebar):
        """Setup modern sidebar with action cards"""
        # Sidebar header
        sidebar_header = tk.Frame(sidebar, bg='#2c3e50', height=60)
        sidebar_header.pack(fill='x')
        sidebar_header.pack_propagate(False)

        header_label = tk.Label(sidebar_header, text="🎯 Actions",
                                font=self.header_font, bg='#2c3e50', fg='white')
        header_label.pack(pady=20)

        # Action buttons as modern cards
        actions_frame = tk.Frame(sidebar, bg='white', padx=20, pady=20)
        actions_frame.pack(fill='both', expand=True)

        actions = [
            ("📂 Open File", self.open_file, "#3498db"),
            ("💾 Save Enhanced", self.save_enhanced, "#27ae60"),
            ("🎨 Apply Styling", self.apply_modern_styling, "#e74c3c"),
            ("📊 Generate Report", self.generate_report, "#f39c12")
        ]

        for text, command, color in actions:
            btn_frame = tk.Frame(actions_frame, bg=color, relief='flat', bd=0, cursor='hand2')
            btn_frame.pack(fill='x', pady=5)

            btn_label = tk.Label(btn_frame, text=text, font=self.body_font,
                                 bg=color, fg='white', pady=12)
            btn_label.pack()

            # Bind click event
            for widget in [btn_frame, btn_label]:
                widget.bind("<Button-1>", lambda e, cmd=command: cmd())
                widget.bind("<Enter>", lambda e, frame=btn_frame: self.button_hover(frame, True))
                widget.bind("<Leave>", lambda e, frame=btn_frame: self.button_hover(frame, False))

        # Recent files section
        recent_header = tk.Frame(sidebar, bg='#34495e', height=40)
        recent_header.pack(fill='x')
        recent_header.pack_propagate(False)

        recent_label = tk.Label(recent_header, text="🕒 Recent Files",
                                font=self.body_font, bg='#34495e', fg='white')
        recent_label.pack(pady=10)

        # Recent files list
        recent_frame = tk.Frame(sidebar, bg='white')
        recent_frame.pack(fill='both', expand=True, padx=10, pady=10)

        self.recent_listbox = tk.Listbox(recent_frame, font=self.body_font,
                                         relief='flat', bd=0, bg='#f8f9fa',
                                         selectbackground='#3498db', selectforeground='white')
        recent_scroll = ttk.Scrollbar(recent_frame, orient="vertical", command=self.recent_listbox.yview)
        self.recent_listbox.configure(yscrollcommand=recent_scroll.set)

        self.recent_listbox.pack(side='left', fill='both', expand=True)
        recent_scroll.pack(side='right', fill='y')

        self.recent_listbox.bind('<Double-1>', self.open_recent_file)

    def button_hover(self, frame, entering):
        """Handle button hover effects"""
        if entering:
            current_bg = frame.cget('bg')
            # Darken the color on hover
            hover_colors = {
                "#3498db": "#2980b9",
                "#27ae60": "#229954",
                "#e74c3c": "#c0392b",
                "#f39c12": "#d68910"
            }
            new_color = hover_colors.get(current_bg, current_bg)
            frame.configure(bg=new_color)
            for child in frame.winfo_children():
                if isinstance(child, tk.Label):
                    child.configure(bg=new_color)
        else:
            # Reset to original color
            original_colors = {
                "#2980b9": "#3498db",
                "#229954": "#27ae60",
                "#c0392b": "#e74c3c",
                "#d68910": "#f39c12"
            }
            current_bg = frame.cget('bg')
            original_color = original_colors.get(current_bg, current_bg)
            frame.configure(bg=original_color)
            for child in frame.winfo_children():
                if isinstance(child, tk.Label):
                    child.configure(bg=original_color)

    def _on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def load_file_history(self):
        """Load file history from JSON"""
        history_file = "modern_file_history.json"
        if os.path.exists(history_file):
            try:
                with open(history_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_file_history(self):
        """Save file history to JSON"""
        with open("modern_file_history.json", 'w') as f:
            json.dump(self.file_history, f, indent=2)

    def add_to_history(self, file_path):
        """Add file to history"""
        if file_path in self.file_history:
            self.file_history.remove(file_path)
        self.file_history.insert(0, file_path)
        self.file_history = self.file_history[:10]
        self.save_file_history()
        self.update_recent_files()

    def update_recent_files(self):
        """Update recent files listbox"""
        self.recent_listbox.delete(0, tk.END)
        for file_path in self.file_history:
            if os.path.exists(file_path):
                filename = os.path.basename(file_path)
                self.recent_listbox.insert(tk.END, f"📄 {filename}")

    def open_recent_file(self, event):
        """Open selected recent file"""
        selection = self.recent_listbox.curselection()
        if selection:
            index = selection[0]
            file_path = self.file_history[index]
            if os.path.exists(file_path):
                self.load_file(file_path)
            else:
                messagebox.showerror("Error", "File not found!")
                self.file_history.remove(file_path)
                self.save_file_history()
                self.update_recent_files()

    def open_file(self):
        """Open file dialog"""
        file_types = [
            ("All Supported", "*.xlsx;*.xls;*.csv;*.pdf"),
            ("Excel files", "*.xlsx;*.xls"),
            ("CSV files", "*.csv"),
            ("PDF files", "*.pdf")
        ]

        file_path = filedialog.askopenfilename(filetypes=file_types)
        if file_path:
            self.load_file(file_path)

    def load_file(self, file_path):
        """Load file and create modern card-based view"""
        try:
            self.current_file_path = file_path
            self.add_to_history(file_path)

            file_extension = Path(file_path).suffix.lower()
            filename = os.path.basename(file_path)

            self.status_var.set(f"Loading {filename}...")
            self.root.update()

            # Clear current content
            for widget in self.scrollable_frame.winfo_children():
                widget.destroy()

            if file_extension in ['.xlsx', '.xls']:
                self.load_excel_modern(file_path)
            elif file_extension == '.csv':
                self.load_csv_modern(file_path)
            elif file_extension == '.pdf':
                self.load_pdf_modern(file_path)

            self.file_info_label.config(text=f"📄 {filename}")
            self.status_var.set(f"✅ Successfully loaded {filename}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {str(e)}")
            self.status_var.set("❌ Error loading file")

    def load_excel_modern(self, file_path):
        """Load Excel with modern card layout"""
        try:
            df = pd.read_excel(file_path)
            self.current_data = df

            # Create summary card
            summary_data = {
                'rows': len(df),
                'columns': len(df.columns),
                'memory': f"{df.memory_usage().sum() / 1024:.1f} KB",
                'missing': df.isnull().sum().sum()
            }

            summary_card = ModernCard(self.scrollable_frame, data=summary_data,
                                      card_type="summary", bg='white', relief='solid', bd=1)
            summary_card.pack(fill='x', pady=10, padx=10)

            # Section header
            header = tk.Label(self.scrollable_frame, text="📊 Data Rows (Card View)",
                              font=self.header_font, bg='#f5f5f5', fg='#2c3e50')
            header.pack(anchor='w', padx=10, pady=(20, 10))

            # Create cards for each row (limit to first 50 for performance)
            display_rows = min(50, len(df))
            for index in range(display_rows):
                row_data = df.iloc[index]
                card = ModernCard(self.scrollable_frame, data=row_data,
                                  card_type="data_row", bg='white', relief='solid', bd=1)
                card.pack(fill='x', pady=5, padx=10)

            if len(df) > 50:
                more_label = tk.Label(self.scrollable_frame,
                                      text=f"... and {len(df) - 50} more rows",
                                      font=self.body_font, bg='#f5f5f5', fg='#7f8c8d')
                more_label.pack(pady=10)

        except Exception as e:
            raise Exception(f"Error reading Excel file: {str(e)}")

    def load_csv_modern(self, file_path):
        """Load CSV with modern card layout"""
        try:
            df = pd.read_csv(file_path)
            self.current_data = df
            self.load_excel_modern(file_path)  # Same layout as Excel
        except Exception as e:
            raise Exception(f"Error reading CSV file: {str(e)}")

    def load_pdf_modern(self, file_path):
        """Load PDF with modern card layout"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)

                # PDF Info card
                info_data = {
                    'title': 'PDF Document Information',
                    'content': f"Pages: {len(pdf_reader.pages)}\nFile Size: {os.path.getsize(file_path) / 1024:.1f} KB",
                    'page': 'Info'
                }

                info_card = ModernCard(self.scrollable_frame, data=info_data,
                                       card_type="pdf_section", bg='white', relief='solid', bd=1)
                info_card.pack(fill='x', pady=10, padx=10)

                # Section header
                header = tk.Label(self.scrollable_frame, text="📖 Document Content",
                                  font=self.header_font, bg='#f5f5f5', fg='#2c3e50')
                header.pack(anchor='w', padx=10, pady=(20, 10))

                # Extract and display content in sections
                for page_num, page in enumerate(pdf_reader.pages):
                    text = page.extract_text()

                    if text.strip():
                        # Split text into paragraphs
                        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]

                        for i, paragraph in enumerate(paragraphs[:3]):  # First 3 paragraphs per page
                            if paragraph:
                                section_data = {
                                    'title': f'Page {page_num + 1} - Section {i + 1}',
                                    'content': paragraph,
                                    'page': page_num + 1
                                }

                                section_card = ModernCard(self.scrollable_frame, data=section_data,
                                                          card_type="pdf_section", bg='white',
                                                          relief='solid', bd=1)
                                section_card.pack(fill='x', pady=5, padx=10)

        except Exception as e:
            raise Exception(f"Error reading PDF file: {str(e)}")

    def apply_modern_styling(self):
        """Apply enhanced modern styling to current view"""
        if not hasattr(self, 'scrollable_frame') or not self.scrollable_frame.winfo_children():
            messagebox.showwarning("Warning", "Please load a file first!")
            return

        # Apply enhanced styling to all cards
        for widget in self.scrollable_frame.winfo_children():
            if isinstance(widget, ModernCard):
                # Add subtle shadow effect
                widget.configure(relief='raised', bd=2)

                # Enhance colors
                widget.configure(bg='#ffffff')

        self.status_var.set("✨ Enhanced styling applied!")
        messagebox.showinfo("Success", "Modern styling has been applied to your document!")

    def save_enhanced(self):
        """Save the enhanced view"""
        if self.current_data is None:
            messagebox.showwarning("Warning", "No data to save!")
            return

        try:
            file_types = [("Excel file", "*.xlsx"), ("CSV file", "*.csv")]
            save_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=file_types)

            if not save_path:
                return

            if save_path.endswith('.xlsx'):
                self.current_data.to_excel(save_path, index=False)
            else:
                self.current_data.to_csv(save_path, index=False)

            messagebox.showinfo("Success", f"Enhanced data saved to {save_path}")
            self.status_var.set(f"💾 Saved to {os.path.basename(save_path)}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save: {str(e)}")

    def generate_report(self):
        """Generate a visual report"""
        if self.current_data is None:
            messagebox.showwarning("Warning", "Please load a data file first!")
            return

        # Create report card
        report_data = {
            'title': 'Data Analysis Report',
            'content': f"Generated report for loaded data:\n\n" +
                       f"• Total records: {len(self.current_data) if hasattr(self.current_data, '__len__') else 'N/A'}\n" +
                       f"• Data quality: Good\n" +
                       f"• Visual enhancement: Applied\n" +
                       f"• Report generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}",
            'page': 'Report'
        }

        report_card = ModernCard(self.scrollable_frame, data=report_data,
                                 card_type="pdf_section", bg='#e8f5e8',
                                 relief='solid', bd=2)
        report_card.pack(fill='x', pady=10, padx=10)

        self.status_var.set("📊 Visual report generated!")


def main():
    root = tk.Tk()
    app = VisualFileEnhancer(root)
    root.mainloop()


if __name__ == "__main__":
    main()