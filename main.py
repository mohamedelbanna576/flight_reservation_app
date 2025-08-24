# main.py
import tkinter as tk
from home import Home
from booking import Booking
from reservations import Reservations
from edit_reservation import EditReservation
import database
from style import Colors, Fonts, Spacing, Dimensions, create_nav_button_style

class App(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        self.title("FlySky Reservations")
        self.geometry(f"{Dimensions.MIN_WINDOW_WIDTH}x{Dimensions.MIN_WINDOW_HEIGHT}")
        self.minsize(Dimensions.MIN_WINDOW_WIDTH, Dimensions.MIN_WINDOW_HEIGHT)
        self.configure(bg=Colors.BACKGROUND)
        database.create_table()

        # Create main layout structure
        self.create_header()
        self.create_main_container()
        self.create_frames()
        
        # Set initial page
        self.show_frame("Home")
        self.current_page = "Home"

    def create_header(self):
        """Create enhanced navigation header"""
        # Main header container
        self.header = tk.Frame(self, bg=Colors.HEADER_BACKGROUND, height=70)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)  # Maintain fixed height
        
        # Header content container
        header_content = tk.Frame(self.header, bg=Colors.HEADER_BACKGROUND)
        header_content.pack(fill="both", expand=True, padx=Spacing.LG, pady=Spacing.SM)
        
        # Logo section
        logo_frame = tk.Frame(header_content, bg=Colors.HEADER_BACKGROUND)
        logo_frame.pack(side="left", fill="y")
        
        logo_icon = tk.Label(logo_frame, text="✈️", 
                           fg=Colors.WHITE, bg=Colors.HEADER_BACKGROUND, 
                           font=(Fonts.PRIMARY_FONT[0], 24))
        logo_icon.pack(side="left", pady=Spacing.SM)
        
        logo_text = tk.Label(logo_frame, text="FlySky Reservations", 
                           fg=Colors.WHITE, bg=Colors.HEADER_BACKGROUND, 
                           font=(Fonts.PRIMARY_FONT[0], 18, "bold"))
        logo_text.pack(side="left", padx=(Spacing.SM, 0), pady=Spacing.SM)
        
        # Navigation section
        self.nav_frame = tk.Frame(header_content, bg=Colors.HEADER_BACKGROUND)
        self.nav_frame.pack(side="right", fill="y")
        
        # Navigation buttons with enhanced styling
        self.nav_buttons = {}
        nav_items = [
            ("Home", "🏠", "Home"),
            ("Book Flight", "📝", "Booking"),
            ("My Reservations", "📋", "Reservations")
        ]
        
        for text, icon, page in nav_items:
            btn_frame = tk.Frame(self.nav_frame, bg=Colors.HEADER_BACKGROUND)
            btn_frame.pack(side="left", padx=Spacing.XS)
            
            btn = tk.Button(btn_frame, text=f"{icon} {text}", 
                          command=lambda p=page: self.show_frame(p),
                          **create_nav_button_style())
            btn.pack(fill="both", expand=True)
            
            # Add hover effects
            self.add_button_hover_effect(btn)
            self.nav_buttons[page] = btn
        
        # Add separator line
        separator = tk.Frame(self, bg=Colors.GRAY_200, height=1)
        separator.pack(fill="x")

    def create_main_container(self):
        """Create main content container with better layout"""
        self.container = tk.Frame(self, bg=Colors.BACKGROUND)
        self.container.pack(side="top", fill="both", expand=True, padx=Spacing.LG, pady=Spacing.LG)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

    def create_frames(self):
        """Initialize all page frames"""
        self.frames = {}
        for F in (Home, Booking, Reservations, EditReservation):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

    def add_button_hover_effect(self, button):
        """Add hover effects to navigation buttons"""
        original_bg = button.cget('bg')
        hover_bg = Colors.PRIMARY_DARK
        
        def on_enter(e):
            button.configure(bg=hover_bg)
        
        def on_leave(e):
            # Keep active state for current page
            if hasattr(self, 'current_page'):
                current_btn = self.nav_buttons.get(self.current_page)
                if button == current_btn:
                    button.configure(bg=Colors.PRIMARY_LIGHT)
                else:
                    button.configure(bg=original_bg)
            else:
                button.configure(bg=original_bg)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def show_frame(self, page_name):
        """Show the specified frame and update navigation state"""
        frame = self.frames[page_name]
        frame.tkraise()
        
        # Update current page tracking
        self.current_page = page_name
        
        # Update navigation button states
        self.update_nav_button_states()
        
        # Load data if needed
        if page_name == "Reservations":
            frame.load_data()

    def show_edit(self, res_id):
        """Show edit reservation frame with specific reservation data"""
        frame = self.frames["EditReservation"]
        frame.load_data(res_id)
        frame.tkraise()
        
        # Update navigation state
        self.current_page = "EditReservation"
        self.update_nav_button_states()

    def update_nav_button_states(self):
        """Update navigation button visual states based on current page"""
        for page, button in self.nav_buttons.items():
            if page == self.current_page:
                button.configure(bg=Colors.PRIMARY_LIGHT)
            else:
                button.configure(bg=Colors.HEADER_BACKGROUND)

if __name__ == "__main__":
    app = App()
    app.mainloop()