"""
_TEMPLATE_WIN.py

A template with necessary functions for any window in the OpenVoltam project.
"""

from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtWidgets import (
    QMainWindow
)

class WindowName(QMainWindow):
    def __init__(self, parent, *args):  
        super().__init__()                                      # if path, load sample deets, else load empty edit window for new sample
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)  # 
        self.parent = parent
        self.force_close = False
        setup_status_bar(self)                  # inits status bar, sets up progress bar
        self.settings = self.parent.settings
        
        
        
        # Setup widgets, layout, and (if necessary) mode here
        
        # Then set the text on the window and all its widgets
        self.set_text()

        
        
    def update_win(self):
        """Designed to be called when parent's data has been reloaded.
        Updates this window with new data as needed"""
        data = self.parent.data
        # update window widgets here
        
    def set_text(self):
        lang = get_lang(self)
        print('setting text on TEMPLATE window in '+lang)
        # Set text here
            
    def event(self, event):                                 # General purpose event handler
        if event.type() == QEvent.Type.ActivationChange:    # Check if the event is changing the activation status of the window
            if self.isActiveWindow():                       #   Check whether the event *activated* the window
                main = self.parent
                welcome = main.parent
                if not fileOkRoutine(welcome, main, self):      # Run routine to check if file is okay
                    return True
        return QMainWindow.event(self, event)               # Forward all events to appropriate QMainWindow event handler
    
    def closeEvent(self, event):
        """
        Event handler for close event."""
        if self.force_close:
            self.accept_close(event)
        # add close/save logic here
        #
        self.accept_close(event)
        #
        ###########################
        
        
    def accept_close(self, closeEvent):
        """Take in a close event. Removes the reference to itself in the parent's
        self.children list (so reference can be cleared from memory) and accepts
        the passed event."""
        if self in self.parent.children:
            self.parent.children.remove(self)
        closeEvent.accept()
                                        
