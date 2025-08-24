# style.py - Centralized styling system for the Flight Reservation App

class Colors:
    # Primary colors
    PRIMARY = "#1E3A8A"  # Deep blue
    PRIMARY_LIGHT = "#3B82F6"  # Lighter blue
    PRIMARY_DARK = "#1E40AF"  # Darker blue
    
    # Secondary colors
    SECONDARY = "#F59E0B"  # Amber
    SECONDARY_LIGHT = "#FCD34D"  # Light amber
    
    # Neutral colors
    WHITE = "#FFFFFF"
    GRAY_50 = "#F9FAFB"
    GRAY_100 = "#F3F4F6"
    GRAY_200 = "#E5E7EB"
    GRAY_300 = "#D1D5DB"
    GRAY_400 = "#9CA3AF"
    GRAY_500 = "#6B7280"
    GRAY_600 = "#4B5563"
    GRAY_700 = "#374151"
    GRAY_800 = "#1F2937"
    GRAY_900 = "#111827"
    
    # Status colors
    SUCCESS = "#10B981"
    WARNING = "#F59E0B"
    ERROR = "#EF4444"
    INFO = "#3B82F6"
    
    # Background colors
    BACKGROUND = "#F8FAFC"
    CARD_BACKGROUND = "#FFFFFF"
    HEADER_BACKGROUND = "#1E3A8A"

class Fonts:
    # Font families
    PRIMARY_FONT = ("Segoe UI", "Arial", "sans-serif")
    SECONDARY_FONT = ("Arial", "sans-serif")
    
    # Font sizes
    TITLE_SIZE = 28
    SUBTITLE_SIZE = 20
    HEADING_SIZE = 16
    BODY_SIZE = 12
    SMALL_SIZE = 10
    
    # Font weights (simulated with font variations)
    BOLD = ("Segoe UI", 12, "bold")
    NORMAL = ("Segoe UI", 12, "normal")

class Spacing:
    # Padding and margins
    XS = 4
    SM = 8
    MD = 16
    LG = 24
    XL = 32
    XXL = 48
    
    # Component specific spacing
    BUTTON_PADDING_X = 20
    BUTTON_PADDING_Y = 10
    CARD_PADDING = 24
    FORM_SPACING = 12

class Dimensions:
    # Common dimensions
    BUTTON_HEIGHT = 40
    INPUT_HEIGHT = 36
    CARD_MIN_WIDTH = 300
    CARD_MIN_HEIGHT = 200

    # Window dimensions
    MIN_WINDOW_WIDTH = 1920
    MIN_WINDOW_HEIGHT = 1080


def create_button_style(bg_color=Colors.PRIMARY, fg_color=Colors.WHITE, hover_bg=None):
    """Create a consistent button style dictionary"""
    if hover_bg is None:
        hover_bg = Colors.PRIMARY_DARK if bg_color == Colors.PRIMARY else bg_color
    
    return {
        'bg': bg_color,
        'fg': fg_color,
        'font': (Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE, 'normal'),
        'bd': 0,
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': Spacing.BUTTON_PADDING_X,
        'pady': Spacing.BUTTON_PADDING_Y,
        'activebackground': hover_bg,
        'activeforeground': fg_color
    }

def create_entry_style():
    """Create a consistent entry field style dictionary"""
    return {
        'font': (Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE),
        'bd': 1,
        'relief': 'solid',
        'highlightthickness': 2,
        'highlightcolor': Colors.PRIMARY,
        'highlightbackground': Colors.GRAY_300
    }

def create_label_style(size=Fonts.BODY_SIZE, color=Colors.GRAY_700, bg=Colors.WHITE):
    """Create a consistent label style dictionary"""
    return {
        'font': (Fonts.PRIMARY_FONT[0], size),
        'fg': color,
        'bg': bg
    }

def create_card_style():
    """Create a consistent card style dictionary"""
    return {
        'bg': Colors.CARD_BACKGROUND,
        'bd': 1,
        'relief': 'solid',
        'padx': Spacing.CARD_PADDING,
        'pady': Spacing.CARD_PADDING
    }

def create_nav_button_style():
    """Create navigation button style"""
    return {
        'bg': Colors.HEADER_BACKGROUND,
        'fg': Colors.WHITE,
        'font': (Fonts.PRIMARY_FONT[0], Fonts.BODY_SIZE, 'normal'),
        'bd': 0,
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': Spacing.LG,
        'pady': Spacing.SM,
        'activebackground': Colors.PRIMARY_DARK,
        'activeforeground': Colors.WHITE
    }