"""
settings.py

A window in which the user can set any settings
"""
from global_scripts import ov_globals as g
from global_scripts import ov_lang as l
from global_scripts.ov_functions import *

from pathlib import Path

from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QComboBox
)

class WindowSettings(QMainWindow):
    def __init__(self, parent):  
        super().__init__()                          # if path, load sample deets, else load empty edit window for new sample
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.parent = parent
        setup_status_bar(self)                  # inits status bar, sets up progress bar
        self.force_close = False
        self.reload_required = False
        self.loading = True
        self.path = self.parent.settings_path
        self.settings = self.parent.settings
        
        # Titles
        self.lbl_title = QLabel('...')
        
        #Language
        self.lbl_lang = QLabel('...')
        self.lang = QComboBox()
        self.lang.currentIndexChanged.connect(self.language_changed)
        for key in l.LANGS.keys():
            self.lang.addItem(key, l.LANGS[key])
        self.lang.model().sort(self.lang.modelColumn())                     # Sort A-Z
        
        
        
        
        
        # Set layout
        v1 = QVBoxLayout()
        v1.addWidget(self.lbl_title)
        v1.addLayout(horizontalize([self.lbl_lang, self.lang]))
        
        w = QWidget()
        w.setLayout(v1)
        self.setCentralWidget(w)
        
        self.set_text()
        self.loading = False                                                # Shut off loading flag to enable changes!
        
    def language_changed(self):
        if self.loading:
            return
        self.save_settings()                            # save all the settings
        lang = get_lang(self)
        self.set_text_all_descendants_from(self.parent) # update text on parent (welcome) and all its descendants
                                                        #   based on selected language (updates all windows)
        
    def set_text_all_descendants_from(self, win):
        """Takes in a starting window. Calls the that window's set_text method,
        win.set_text(). Then recursively calls the set_text method on all descendents
        of that starting window"""
        
        win.settings = self.settings    # set settings on that window
        win.set_text()                  # set text on that window
        
        if type(win.children) == type([]):                      # If window hsa children
            for child in win.children:                          # loop thru all children               
                self.set_text_all_descendants_from(child) # Call this same method for each child
    
    def save_settings(self):
        
        if self.loading:
            return
        # Bundle the data into a dictionary
        self.settings = {}
        self.settings[g.SET_LANG] = str(self.lang.itemData(self.lang.currentIndex()))
        
        # Show 'saving...' status in new language if language has been changed
        lang = get_lang(self)               # This line must come AFTER building self.settings dict 
        self.status.showMessage(get_text(l.SB_SAVE_STRT, lang))
        
        # Write!
        self.parent.settings = self.settings            # update the settings on Welcome win
        write_data_to_file(self.path, self.settings)    # Save settings to file 
        self.status.showMessage(get_text(l.SB_SAVE_GOOD, lang), g.SB_DURATION)
        
        
        
        
    def update_win(self):
        """Designed to be called when parent's data has been reloaded.
        Updates this window with new data as needed"""
        data = self.parent.data
        
    def set_text(self):
        lang = get_lang(self)
        
        #Set fixed text
        self.setWindowTitle(get_text(l.SET_WIN_TITLE, lang))              # Title of window (on header bar)
        txt(self.lbl_title, l.SET_TITLE, lang)                  # In-window title
        txt(self.lbl_lang, l.SET_LANG, lang)                    # Language label
        
        # Select correct langugae from menu
        lang_lbl = list(l.LANGS.keys())[list(l.LANGS.values()).index(lang)]
        self.lang.setCurrentText(lang_lbl)
    
    def closeEvent(self, event):
        self.accept_close(event)
        
        
    def accept_close(self, closeEvent):
        """Take in a close event. Removes the reference to itself in the parent's
        self.children list (so reference can be cleared from memory) and accepts
        the passed event."""
        if self in self.parent.children:
            self.parent.children.remove(self)
        closeEvent.accept()
                                        
