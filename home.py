# home.py
import tkinter as tk
from style import Colors, Fonts, Spacing, create_button_style, create_label_style, create_card_style

class Home(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg=Colors.BACKGROUND)
        self.controller = controller
        
        # Create main content container
        main_container = tk.Frame(self, bg=Colors.BACKGROUND)
        main_container.pack(fill="both", expand=True, padx=Spacing.XXL, pady=Spacing.LG)
        
        # Hero section
        self.create_hero_section(main_container)
        
        # Feature cards section
        self.create_feature_cards(main_container)
        
        # Quick stats or additional info section
        self.create_info_section(main_container)

    def create_hero_section(self, parent):
        """Create the hero section with welcome message"""
        hero_frame = tk.Frame(parent, bg=Colors.BACKGROUND)
        hero_frame.pack(fill="x", pady=(0, Spacing.XXL))
        
        # Main title
        welcome = tk.Label(hero_frame, text="Welcome to FlySky Reservations", 
                          font=(Fonts.PRIMARY_FONT[0], Fonts.TITLE_SIZE, "bold"), 
                          fg=Colors.PRIMARY, bg=Colors.BACKGROUND)
        welcome.pack(pady=(0, Spacing.MD))
        
        # Subtitle
        subheader = tk.Label(hero_frame, 
                           text="Your trusted partner for seamless flight booking and reservation management",
                           font=(Fonts.PRIMARY_FONT[0], Fonts.HEADING_SIZE), 
                           fg=Colors.GRAY_600, bg=Colors.BACKGROUND)
        subheader.pack(pady=(0, Spacing.SM))
        
        # Description
        description = tk.Label(hero_frame,
                             text="Experience hassle-free flight reservations with our intuitive system designed for modern travelers",
                             font=(Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE),
                             fg=Colors.GRAY_500, bg=Colors.BACKGROUND)
        description.pack()

    def create_feature_cards(self, parent):
        """Create feature cards section"""
        cards_container = tk.Frame(parent, bg=Colors.BACKGROUND)
        cards_container.pack(fill="x", pady=(0, Spacing.XXL))
        
        # Cards frame with proper spacing
        cards_frame = tk.Frame(cards_container, bg=Colors.BACKGROUND)
        cards_frame.pack(expand=True)
        
        # Configure grid weights for responsive layout
        cards_frame.grid_columnconfigure(0, weight=1)
        cards_frame.grid_columnconfigure(1, weight=1)
        cards_frame.grid_columnconfigure(2, weight=1)
        
        # Book Flight Card
        self.create_feature_card(cards_frame, 0, 0,
                               icon="✈️",
                               title="Book a Flight",
                               description="Reserve your next flight with our streamlined booking process. Quick, secure, and reliable.",
                               button_text="Start Booking",
                               action=lambda: self.controller.show_frame("Booking"),
                               accent_color=Colors.PRIMARY)
        
        # View Reservations Card
        self.create_feature_card(cards_frame, 0, 1,
                               icon="📋",
                               title="My Reservations",
                               description="Manage your existing reservations, view details, modify bookings, or cancel if needed.",
                               button_text="View Reservations",
                               action=lambda: self.controller.show_frame("Reservations"),
                               accent_color=Colors.SECONDARY)
        
        # Support Card
        self.create_feature_card(cards_frame, 0, 2,
                               icon="🎧",
                               title="Customer Support",
                               description="Need help? Our dedicated support team is here to assist you with any questions.",
                               button_text="Get Help",
                               action=self.show_support_info,
                               accent_color=Colors.SUCCESS)

    def create_feature_card(self, parent, row, col, icon, title, description, button_text, action, accent_color):
        """Create an individual feature card"""
        # Card container with shadow effect simulation
        card_container = tk.Frame(parent, bg=Colors.BACKGROUND)
        card_container.grid(row=row, column=col, padx=Spacing.LG, pady=Spacing.MD, sticky="nsew")
        
        # Main card frame
        card = tk.Frame(card_container, bg=Colors.WHITE, bd=1, relief="solid")
        card.pack(fill="both", expand=True, padx=2, pady=2)  # Small offset for shadow effect
        
        # Card content with padding
        content = tk.Frame(card, bg=Colors.WHITE)
        content.pack(fill="both", expand=True, padx=Spacing.LG, pady=Spacing.LG)
        
        # Icon section with colored background
        icon_frame = tk.Frame(content, bg=accent_color, width=60, height=60)
        icon_frame.pack(pady=(0, Spacing.MD))
        icon_frame.pack_propagate(False)
        
        icon_label = tk.Label(icon_frame, text=icon, 
                            font=(Fonts.PRIMARY_FONT[0], 24), 
                            bg=accent_color, fg=Colors.WHITE)
        icon_label.pack(expand=True)
        
        # Title
        title_label = tk.Label(content, text=title,
                             font=(Fonts.PRIMARY_FONT[0], Fonts.HEADING_SIZE, "bold"),
                             fg=Colors.GRAY_800, bg=Colors.WHITE)
        title_label.pack(pady=(0, Spacing.SM))
        
        # Description
        desc_label = tk.Label(content, text=description,
                            font=(Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE),
                            fg=Colors.GRAY_600, bg=Colors.WHITE,
                            wraplength=250, justify="center")
        desc_label.pack(pady=(0, Spacing.LG))
        
        # Action button
        btn = tk.Button(content, text=button_text, command=action,
                       **create_button_style(bg_color=accent_color))
        btn.pack()
        
        # Add hover effect to the entire card
        self.add_card_hover_effect(card, card_container)

    def add_card_hover_effect(self, card, container):
        """Add subtle hover effect to cards"""
        def on_enter(e):
            card.configure(relief="raised", bd=2)
            container.configure(bg=Colors.GRAY_50)
        
        def on_leave(e):
            card.configure(relief="solid", bd=1)
            container.configure(bg=Colors.BACKGROUND)
        
        # Bind to both card and its children
        def bind_recursive(widget):
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
            for child in widget.winfo_children():
                bind_recursive(child)
        
        bind_recursive(card)

    def create_info_section(self, parent):
        """Create additional information section"""
        info_frame = tk.Frame(parent, bg=Colors.BACKGROUND)
        info_frame.pack(fill="x", pady=(Spacing.LG, 0))
        
        # Info container with background
        info_container = tk.Frame(info_frame, bg=Colors.GRAY_50, bd=1, relief="solid")
        info_container.pack(fill="x", padx=Spacing.XXL, pady=Spacing.LG)
        
        # Info content
        info_content = tk.Frame(info_container, bg=Colors.GRAY_50)
        info_content.pack(fill="x", padx=Spacing.LG, pady=Spacing.LG)
        
        # Title
        info_title = tk.Label(info_content, text="Why Choose FlySky?",
                            font=(Fonts.PRIMARY_FONT[0], Fonts.SUBTITLE_SIZE, "bold"),
                            fg=Colors.PRIMARY, bg=Colors.GRAY_50)
        info_title.pack(pady=(0, Spacing.MD))
        
        # Features grid
        features_frame = tk.Frame(info_content, bg=Colors.GRAY_50)
        features_frame.pack(fill="x")
        
        features = [
            ("🔒", "Secure Booking", "Your data is protected with industry-standard security"),
            ("⚡", "Fast & Easy", "Book flights in just a few clicks"),
            ("📱", "User Friendly", "Intuitive interface designed for everyone"),
            ("🎯", "Reliable", "Trusted by thousands of satisfied customers")
        ]
        
        for i, (icon, title, desc) in enumerate(features):
            feature_frame = tk.Frame(features_frame, bg=Colors.GRAY_50)
            feature_frame.grid(row=i//2, column=i%2, padx=Spacing.LG, pady=Spacing.SM, sticky="w")
            
            tk.Label(feature_frame, text=f"{icon} {title}",
                   font=(Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE, "bold"),
                   fg=Colors.GRAY_700, bg=Colors.GRAY_50).pack(anchor="w")
            
            tk.Label(feature_frame, text=desc,
                   font=(Fonts.PRIMARY_FONT[0], Fonts.SMALL_SIZE),
                   fg=Colors.GRAY_600, bg=Colors.GRAY_50,
                   wraplength=200).pack(anchor="w", padx=(20, 0))

    def show_support_info(self):
        """Show support information (placeholder)"""
        import tkinter.messagebox as messagebox
        messagebox.showinfo("Customer Support", 
                          "For assistance, please contact:\n\n"
                          "📧 Email: support@flysky.com\n"
                          "📞 Phone: 1-800-FLY-SKY\n"
                          "🕒 Hours: 24/7 Support Available")