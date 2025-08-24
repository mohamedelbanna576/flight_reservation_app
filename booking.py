# booking.py
import tkinter as tk
from tkinter import messagebox
import database
from style import Colors, Fonts, Spacing, create_button_style, create_entry_style, create_label_style

def add_placeholder(entry, placeholder):
    """Add placeholder text to entry widgets with improved styling"""
    entry.insert(0, placeholder)
    entry.config(fg=Colors.GRAY_400)
    
    def on_focus_in(event):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg=Colors.GRAY_800)
    
    def on_focus_out(event):
        if entry.get() == '':
            entry.insert(0, placeholder)
            entry.config(fg=Colors.GRAY_400)
    
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

class Booking(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg=Colors.BACKGROUND)
        self.controller = controller
        
        # Main container with better spacing
        main_container = tk.Frame(self, bg=Colors.BACKGROUND)
        main_container.pack(fill="both", expand=True, padx=Spacing.XXL, pady=Spacing.LG)
        
        # Page header
        self.create_header(main_container)
        
        # Booking form
        self.create_booking_form(main_container)

    def create_header(self, parent):
        """Create page header with title and description"""
        header_frame = tk.Frame(parent, bg=Colors.BACKGROUND)
        header_frame.pack(fill="x", pady=(0, Spacing.XXL))
        
        # Title
        title = tk.Label(header_frame, text="Book Your Flight", 
                        font=(Fonts.PRIMARY_FONT[0], Fonts.TITLE_SIZE, "bold"), 
                        fg=Colors.PRIMARY, bg=Colors.BACKGROUND)
        title.pack(pady=(0, Spacing.SM))
        
        # Subtitle
        subtitle = tk.Label(header_frame, 
                          text="Fill in your details below to reserve your seat",
                          font=(Fonts.PRIMARY_FONT[0], Fonts.HEADING_SIZE), 
                          fg=Colors.GRAY_600, bg=Colors.BACKGROUND)
        subtitle.pack()

    def create_booking_form(self, parent):
        """Create the main booking form with enhanced styling"""
        # Form container
        form_container = tk.Frame(parent, bg=Colors.BACKGROUND)
        form_container.pack(fill="both", expand=True)
        
        # Center the form
        form_wrapper = tk.Frame(form_container, bg=Colors.BACKGROUND)
        form_wrapper.pack(expand=True)
        
        # Main form frame with card styling
        self.form_frame = tk.Frame(form_wrapper, bg=Colors.WHITE, bd=1, relief="solid")
        self.form_frame.pack(padx=Spacing.XXL, pady=Spacing.LG)
        
        # Form content with padding
        form_content = tk.Frame(self.form_frame, bg=Colors.WHITE)
        form_content.pack(fill="both", expand=True, padx=Spacing.XXL, pady=Spacing.XXL)
        
        # Configure grid weights for responsive layout
        form_content.grid_columnconfigure(0, weight=1)
        form_content.grid_columnconfigure(1, weight=1)
        
        # Form fields
        self.create_form_fields(form_content)
        
        # Action buttons
        self.create_action_buttons(form_content)

    def create_form_fields(self, parent):
        """Create all form input fields"""
        current_row = 0
        
        # Full Name field
        current_row = self.create_field(parent, current_row, "Full Name", "name", 
                                      "Enter your full name", colspan=2)
        
        # Flight Number field
        current_row = self.create_field(parent, current_row, "Flight Number", "flight_num", 
                                      "e.g. FS123", colspan=2)
        
        # Departure and Destination fields (side by side)
        current_row = self.create_field(parent, current_row, "Departure City", "dep", 
                                      "e.g. New York", column=0)
        self.create_field(parent, current_row-1, "Destination City", "dest", 
                         "e.g. London", column=1)
        
        # Date and Seat fields (side by side)
        current_row = self.create_date_field(parent, current_row, "Travel Date", "date", 
                                           "YYYY-MM-DD", column=0)
        self.create_field(parent, current_row-1, "Seat Number", "seat", 
                         "e.g. 12A", column=1)

    def create_field(self, parent, row, label_text, field_name, placeholder, column=0, colspan=1):
        """Create a form field with label and entry"""
        # Label
        label = tk.Label(parent, text=label_text, 
                        **create_label_style(size=Fonts.BODY_SIZE, color=Colors.GRAY_700, bg=Colors.WHITE))
        label.grid(row=row, column=column, columnspan=colspan, sticky="w", 
                  pady=(Spacing.MD if row > 0 else 0, Spacing.XS), padx=(0, Spacing.MD))
        
        # Entry field
        entry = tk.Entry(parent, **create_entry_style())
        entry.grid(row=row+1, column=column, columnspan=colspan, sticky="ew", 
                  pady=(0, Spacing.SM), padx=(0, Spacing.MD if colspan == 1 else 0))
        
        # Add placeholder
        add_placeholder(entry, placeholder)
        
        # Store reference to the entry
        setattr(self, field_name, entry)
        
        return row + 2

    def create_date_field(self, parent, row, label_text, field_name, placeholder, column=0):
        """Create a date field with calendar icon"""
        # Label
        label = tk.Label(parent, text=label_text, 
                        **create_label_style(size=Fonts.BODY_SIZE, color=Colors.GRAY_700, bg=Colors.WHITE))
        label.grid(row=row, column=column, sticky="w", 
                  pady=(Spacing.MD if row > 0 else 0, Spacing.XS), padx=(0, Spacing.MD))
        
        # Date field container
        date_frame = tk.Frame(parent, bg=Colors.WHITE)
        date_frame.grid(row=row+1, column=column, sticky="ew", 
                       pady=(0, Spacing.SM), padx=(0, Spacing.MD))
        
        # Entry field
        entry = tk.Entry(date_frame, **create_entry_style())
        entry.pack(side="left", fill="x", expand=True)
        
        # Calendar icon
        icon = tk.Label(date_frame, text="📅", bg=Colors.WHITE, 
                       font=(Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE))
        icon.pack(side="right", padx=(Spacing.XS, 0))
        
        # Add placeholder
        add_placeholder(entry, placeholder)
        
        # Store reference to the entry
        setattr(self, field_name, entry)
        
        return row + 2

    def create_action_buttons(self, parent):
        """Create form action buttons"""
        # Button container
        btn_frame = tk.Frame(parent, bg=Colors.WHITE)
        btn_frame.grid(row=10, column=0, columnspan=2, pady=(Spacing.LG, 0), sticky="e")
        
        # Cancel button
        cancel_btn = tk.Button(btn_frame, text="Cancel", 
                             command=lambda: self.controller.show_frame("Home"),
                             **create_button_style(bg_color=Colors.GRAY_500, hover_bg=Colors.GRAY_600))
        cancel_btn.pack(side="left", padx=(0, Spacing.SM))
        
        # Submit button
        submit_btn = tk.Button(btn_frame, text="Book Flight", 
                             command=self.submit,
                             **create_button_style(bg_color=Colors.PRIMARY))
        submit_btn.pack(side="left")
        
        # Add hover effects
        self.add_button_hover_effects([cancel_btn, submit_btn])

    def add_button_hover_effects(self, buttons):
        """Add hover effects to buttons"""
        for button in buttons:
            original_bg = button.cget('bg')
            
            def create_hover_handlers(btn, orig_bg):
                def on_enter(e):
                    if orig_bg == Colors.PRIMARY:
                        btn.configure(bg=Colors.PRIMARY_DARK)
                    elif orig_bg == Colors.GRAY_500:
                        btn.configure(bg=Colors.GRAY_600)
                
                def on_leave(e):
                    btn.configure(bg=orig_bg)
                
                return on_enter, on_leave
            
            on_enter, on_leave = create_hover_handlers(button, original_bg)
            button.bind("<Enter>", on_enter)
            button.bind("<Leave>", on_leave)

    def submit(self):
        """Submit the booking form with validation"""
        # Get values, checking for placeholder text
        name = self.name.get() if self.name.get() != "Enter your full name" else ""
        flight_num = self.flight_num.get() if self.flight_num.get() != "e.g. FS123" else ""
        dep = self.dep.get() if self.dep.get() != "e.g. New York" else ""
        dest = self.dest.get() if self.dest.get() != "e.g. London" else ""
        date = self.date.get() if self.date.get() != "YYYY-MM-DD" else ""
        seat = self.seat.get() if self.seat.get() != "e.g. 12A" else ""
        
        # Validate all fields are filled
        data = (name, flight_num, dep, dest, date, seat)
        if all(data):
            try:
                database.insert_reservation(data)
                messagebox.showinfo("Success", 
                                  f"Flight booked successfully!\n\n"
                                  f"Passenger: {name}\n"
                                  f"Flight: {flight_num}\n"
                                  f"Route: {dep} → {dest}\n"
                                  f"Date: {date}\n"
                                  f"Seat: {seat}")
                self.clear_form()
                self.controller.show_frame("Home")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to book flight: {str(e)}")
        else:
            messagebox.showerror("Error", "All fields are required!")

    def clear_form(self):
        """Clear all form fields"""
        fields = [self.name, self.flight_num, self.dep, self.dest, self.date, self.seat]
        placeholders = ["Enter your full name", "e.g. FS123", "e.g. New York", 
                       "e.g. London", "YYYY-MM-DD", "e.g. 12A"]
        
        for field, placeholder in zip(fields, placeholders):
            field.delete(0, tk.END)
            add_placeholder(field, placeholder)
