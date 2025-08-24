# reservations.py
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import database
from booking import add_placeholder
from style import Colors, Fonts, Spacing, create_button_style, create_entry_style, create_label_style

class Reservations(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg=Colors.BACKGROUND)
        self.controller = controller
        
        # Main container
        main_container = tk.Frame(self, bg=Colors.BACKGROUND)
        main_container.pack(fill="both", expand=True, padx=Spacing.XXL, pady=Spacing.LG)
        
        # Page header
        self.create_header(main_container)
        
        # Search and actions bar
        self.create_search_bar(main_container)
        
        # Reservations table
        self.create_reservations_table(main_container)
        
        # Empty state message
        self.create_empty_state(main_container)
        
        # Action buttons
        self.create_action_buttons(main_container)

    def create_header(self, parent):
        """Create page header"""
        header_frame = tk.Frame(parent, bg=Colors.BACKGROUND)
        header_frame.pack(fill="x", pady=(0, Spacing.LG))
        
        # Title
        title = tk.Label(header_frame, text="My Reservations", 
                        font=(Fonts.PRIMARY_FONT[0], Fonts.TITLE_SIZE, "bold"), 
                        fg=Colors.PRIMARY, bg=Colors.BACKGROUND)
        title.pack(pady=(0, Spacing.SM))
        
        # Subtitle
        subtitle = tk.Label(header_frame, 
                          text="Manage your flight bookings and reservations",
                          font=(Fonts.PRIMARY_FONT[0], Fonts.HEADING_SIZE), 
                          fg=Colors.GRAY_600, bg=Colors.BACKGROUND)
        subtitle.pack()

    def create_search_bar(self, parent):
        """Create search and action bar"""
        search_container = tk.Frame(parent, bg=Colors.WHITE, bd=1, relief="solid")
        search_container.pack(fill="x", pady=(0, Spacing.LG))
        
        search_content = tk.Frame(search_container, bg=Colors.WHITE)
        search_content.pack(fill="x", padx=Spacing.LG, pady=Spacing.MD)
        
        # Search section
        search_frame = tk.Frame(search_content, bg=Colors.WHITE)
        search_frame.pack(side="left", fill="x", expand=True)
        
        search_label = tk.Label(search_frame, text="🔍", 
                              font=(Fonts.PRIMARY_FONT[0], Fonts.HEADING_SIZE),
                              fg=Colors.GRAY_500, bg=Colors.WHITE)
        search_label.pack(side="left", padx=(0, Spacing.SM))
        
        self.search_entry = tk.Entry(search_frame, **create_entry_style())
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, Spacing.SM))
        add_placeholder(self.search_entry, "Search by name, flight number, or destination...")
        
        search_btn = tk.Button(search_frame, text="Search", command=self.search,
                             **create_button_style(bg_color=Colors.SECONDARY))
        search_btn.pack(side="left", padx=(0, Spacing.MD))
        
        # Action section
        action_frame = tk.Frame(search_content, bg=Colors.WHITE)
        action_frame.pack(side="right")
        
        book_btn = tk.Button(action_frame, text="📝 Book New Flight", 
                           command=lambda: self.controller.show_frame("Booking"),
                           **create_button_style(bg_color=Colors.PRIMARY))
        book_btn.pack(side="right")

    def create_reservations_table(self, parent):
        """Create the reservations table with enhanced styling"""
        # Table container
        table_container = tk.Frame(parent, bg=Colors.WHITE, bd=1, relief="solid")
        table_container.pack(fill="both", expand=True, pady=(0, Spacing.LG))
        
        # Table header
        table_header = tk.Frame(table_container, bg=Colors.GRAY_50)
        table_header.pack(fill="x", padx=1, pady=1)
        
        header_label = tk.Label(table_header, text="Flight Reservations",
                              font=(Fonts.PRIMARY_FONT[0], Fonts.HEADING_SIZE, "bold"),
                              fg=Colors.GRAY_700, bg=Colors.GRAY_50)
        header_label.pack(pady=Spacing.SM)
        
        # Configure treeview style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure treeview colors
        style.configure("Treeview", 
                       background=Colors.WHITE,
                       foreground=Colors.GRAY_800,
                       rowheight=30,
                       fieldbackground=Colors.WHITE,
                       font=(Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE))
        
        style.configure("Treeview.Heading",
                       background=Colors.GRAY_100,
                       foreground=Colors.GRAY_700,
                       font=(Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE, "bold"))
        
        style.map("Treeview",
                 background=[('selected', Colors.PRIMARY_LIGHT)],
                 foreground=[('selected', Colors.WHITE)])
        
        # Create treeview
        self.tree = ttk.Treeview(table_container, 
                               columns=("ID", "Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"), 
                               show="headings", height=12)
        
        # Configure columns
        columns_config = [
            ("ID", 60, "ID"),
            ("Name", 150, "Passenger Name"),
            ("Flight Number", 120, "Flight"),
            ("Departure", 120, "From"),
            ("Destination", 120, "To"),
            ("Date", 100, "Date"),
            ("Seat Number", 80, "Seat")
        ]
        
        for col_id, width, heading in columns_config:
            self.tree.heading(col_id, text=heading)
            self.tree.column(col_id, width=width, minwidth=50)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(table_container, orient="vertical", command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(table_container, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack table and scrollbars
        self.tree.pack(side="left", fill="both", expand=True, padx=(Spacing.SM, 0), pady=Spacing.SM)
        v_scrollbar.pack(side="right", fill="y", pady=Spacing.SM)
        h_scrollbar.pack(side="bottom", fill="x", padx=Spacing.SM)

    def create_empty_state(self, parent):
        """Create empty state message"""
        self.message_frame = tk.Frame(parent, bg=Colors.WHITE, bd=1, relief="solid")
        
        # Empty state content
        empty_content = tk.Frame(self.message_frame, bg=Colors.WHITE)
        empty_content.pack(expand=True, fill="both", padx=Spacing.XXL, pady=Spacing.XXL)
        
        # Icon
        icon_label = tk.Label(empty_content, text="✈️", 
                            font=(Fonts.PRIMARY_FONT[0], 48),
                            fg=Colors.GRAY_400, bg=Colors.WHITE)
        icon_label.pack(pady=(0, Spacing.LG))
        
        # Title
        no_label = tk.Label(empty_content, text="No Reservations Found", 
                          font=(Fonts.PRIMARY_FONT[0], Fonts.SUBTITLE_SIZE, "bold"),
                          fg=Colors.GRAY_600, bg=Colors.WHITE)
        no_label.pack(pady=(0, Spacing.SM))
        
        # Description
        sub_label = tk.Label(empty_content, 
                           text="You haven't booked any flights yet. Start your journey by booking your first flight!",
                           font=(Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE),
                           fg=Colors.GRAY_500, bg=Colors.WHITE,
                           wraplength=400, justify="center")
        sub_label.pack(pady=(0, Spacing.LG))
        
        # Action button
        book_first_btn = tk.Button(empty_content, text="Book Your First Flight", 
                                 command=lambda: self.controller.show_frame("Booking"),
                                 **create_button_style(bg_color=Colors.PRIMARY))
        book_first_btn.pack()

    def create_action_buttons(self, parent):
        """Create action buttons for table operations"""
        btn_container = tk.Frame(parent, bg=Colors.WHITE, bd=1, relief="solid")
        btn_container.pack(fill="x")
        
        btn_content = tk.Frame(btn_container, bg=Colors.WHITE)
        btn_content.pack(fill="x", padx=Spacing.LG, pady=Spacing.MD)
        
        # Left side - info
        info_frame = tk.Frame(btn_content, bg=Colors.WHITE)
        info_frame.pack(side="left", fill="x", expand=True)
        
        self.info_label = tk.Label(info_frame, text="Select a reservation to edit or delete",
                                 font=(Fonts.PRIMARY_FONT[0], Fonts.SMALL_SIZE),
                                 fg=Colors.GRAY_500, bg=Colors.WHITE)
        self.info_label.pack(side="left")
        
        # Right side - action buttons
        action_frame = tk.Frame(btn_content, bg=Colors.WHITE)
        action_frame.pack(side="right")
        
        # Refresh button
        refresh_btn = tk.Button(action_frame, text="🔄 Refresh", command=self.refresh,
                              **create_button_style(bg_color=Colors.GRAY_500))
        refresh_btn.pack(side="left", padx=(0, Spacing.SM))
        
        # Edit button
        edit_btn = tk.Button(action_frame, text="✏️ Edit Selected", command=self.edit_selected,
                           **create_button_style(bg_color=Colors.SECONDARY))
        edit_btn.pack(side="left", padx=(0, Spacing.SM))
        
        # Delete button
        delete_btn = tk.Button(action_frame, text="🗑️ Delete Selected", command=self.delete_selected,
                             **create_button_style(bg_color=Colors.ERROR))
        delete_btn.pack(side="left")

    def load_data(self, filter_text=''):
        """Load reservation data into the table"""
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get data from database
        if filter_text:
            rows = database.get_reservations_by_name(filter_text)
        else:
            rows = database.get_all_reservations()
        
        # Populate table
        for row in rows:
            self.tree.insert("", tk.END, values=row)
        
        # Show/hide empty state
        if not rows:
            # Hide table and show empty state
            self.tree.master.pack_forget()
            self.message_frame.pack(fill="both", expand=True, pady=(0, Spacing.LG))
            self.info_label.config(text="No reservations found")
        else:
            # Show table and hide empty state
            self.message_frame.pack_forget()
            self.tree.master.pack(fill="both", expand=True, pady=(0, Spacing.LG))
            count = len(rows)
            self.info_label.config(text=f"Showing {count} reservation{'s' if count != 1 else ''}")

    def search(self):
        """Search reservations based on user input"""
        search_text = self.search_entry.get()
        if search_text != "Search by name, flight number, or destination...":
            self.load_data(search_text)
        else:
            self.load_data()

    def refresh(self):
        """Refresh the reservations list"""
        self.search_entry.delete(0, tk.END)
        add_placeholder(self.search_entry, "Search by name, flight number, or destination...")
        self.load_data()

    def edit_selected(self):
        """Edit the selected reservation"""
        selected = self.tree.selection()
        if selected:
            res_id = self.tree.item(selected[0])["values"][0]
            passenger_name = self.tree.item(selected[0])["values"][1]
            
            # Confirm edit action
            result = messagebox.askyesno("Edit Reservation", 
                                       f"Edit reservation for {passenger_name}?")
            if result:
                self.controller.show_edit(res_id)
        else:
            messagebox.showwarning("No Selection", 
                                 "Please select a reservation to edit.")

    def delete_selected(self):
        """Delete the selected reservation"""
        selected = self.tree.selection()
        if selected:
            res_id = self.tree.item(selected[0])["values"][0]
            passenger_name = self.tree.item(selected[0])["values"][1]
            flight_number = self.tree.item(selected[0])["values"][2]
            
            # Confirm deletion
            result = messagebox.askyesno("Delete Reservation", 
                                       f"Are you sure you want to delete the reservation for {passenger_name} on flight {flight_number}?\n\n"
                                       "This action cannot be undone.")
            if result:
                try:
                    database.delete_reservation(res_id)
                    messagebox.showinfo("Success", 
                                      f"Reservation for {passenger_name} has been deleted successfully!")
                    
                    # Refresh the data
                    search_text = self.search_entry.get()
                    if search_text != "Search by name, flight number, or destination...":
                        self.load_data(search_text)
                    else:
                        self.load_data()
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to delete reservation: {str(e)}")
        else:
            messagebox.showwarning("No Selection", 
                                 "Please select a reservation to delete.")