# ov_functions.py
#		

from os.path import exists, getmtime
from tabularjson import parse, stringify, StringifyOptions, is_homogeneous
from re import sub

from json import dumps

from global_scripts import ov_globals as g
from global_scripts import ov_lang as l

from PyQt6.QtCore import Qt 
from PyQt6.QtGui import QAction, QValidator
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMenu,
    QPushButton,
    QCheckBox,
    QComboBox,
    QMessageBox,
    QScrollArea,
    QFrame,
    QFileDialog,
    QGroupBox,
    QProgressBar,
    QInputDialog
)

def encodeCustomName(custom_name):
    return g.CUSTOM_NAME_FLAG+custom_name

def isCustomName(s):
    return s.startswith(g.CUSTOM_NAME_FLAG)

def decodeCustomName(encoded_name):
    return encoded_name.replace(g.CUSTOM_NAME_FLAG, '', 1)

def custText(arr):
    return arr[g.L]
    
#########################################
#                                       #
#   Fns for checking file integrity     #
#                                       #
#   1. fileOkRoutine                    #
#   2. handleMissingFile                #
#   3. handleChangedFile                #
#   4. reopenSession                    #
#   5. closeSession                     #
#                                       #
#########################################
    
def fileOkRoutine(welcome, main, self):
    """Takes in two pyqt QMainWindow objects: the Main Lab Session window for this
    sample (main) and the current window that has triggered the file check (self). 
    Performs the following two checks:
    1. Does the file still exist? (This will be True unless the file's name has been
        changed, it has been moved to a different directory, or it has been deleted).
    2. If 1, Are we still working with the most updated version of the file? This 
        will be True unless a user has manually changed the file or if the file is 
        simultaneously open in multiple instances of OpenVoltam (whyyyyyy i don't know
        but anything is possible!).
    Then it takes the following steps:
        - In either case: sets a flag on the main window object that indicates that
            it is actively dealing with a file issue (this allows it to ignore subsequent
            calls until it has resolved the issue)
        - In the case of 1: Allows the user to choose between immediately closing vs.
            providing a new path to the file (reloating it).
        - In the case of 2: Allows the user to reload the file or close it.
    
    Returns:
        True    -- If there is no error (neither 1 or 2)
        False   -- If either condition 1 or 2 is found"""
    
    if main.dealing_with_file_issue or main.closing:    # Do not continue if an issue is currently being processed
        return
    if not exists(main.path):           # If we CANNOT find the file, ask user to reopen
        handleMissingFile(welcome, main, self)
        return False
    else:                               # If we CAN find the file
        if main.last_modified and main.last_modified != getmtime(main.path):  # If the file has been changed by another program
            handleChangedFile(welcome, main, self)
            return False
        else:                           # If file NOT corrupted
            return True                 # We're good to go! 
            
def handleMissingFile(welcome, main, self):
    main.dealing_with_file_issue = True
    title = 'File issue'
    msg = 'The file may have been renamed or moved.'
    confirm = locateFileMessageBox(title, msg)
    resp = confirm.exec()
    if resp == QMessageBox.StandardButton.Discard:
        closeSession(main, self)
    elif resp == QMessageBox.StandardButton.Ok:
        reopenSession(welcome, main, self)
    main.dealing_with_file_issue = False
    
def handleChangedFile(welcome, main, self):
    main.dealing_with_file_issue = True
    title = 'File issue'
    msg = 'The file contains updates not reflected in OpenVoltam.'
    confirm = reloadMessageBox(title, msg)
    resp = confirm.exec()
    if resp == QMessageBox.StandardButton.Discard:
        closeSession(main, self)
    elif resp == QMessageBox.StandardButton.Ok:
        print('reloading...')
    
        reopenSession(welcome, main, self, main.path)     
    main.dealing_with_file_issue = False    
    
def reopenSession(welcome, main, self, path=False):
    """Takes in a main window object and an optional current window option. Only pass a
    current window object. Pass a current window object if the reopen request is coming
    from a window other than a main win. 
    Asks the user to select a path to the file they want to open. Once they do, shuts 
    down the current main window and all associated windows  and opens the newly 
    selected file."""
    if path: path = ''.join(path)   # Copy entire path (in case pointer gets destroyed in close)
    if main in welcome.children:    # Remove main from welcome.children (because it won't let us 
        welcome.children.remove(main)   # reload with same path otherwise
    welcome.open_session(path)      # Open new session from same path
    closeSession(main, self)        # Close the existing session
    
    
def closeSession(main, self):
    if (not self in main.children) and (self != main):
        self.force_close = True
        self.close()    # If current window triggered this while openeing, it might not yet be in main.children
    main.force_close = True
    main.close()        #   If not, close it first. Then close main (which also closes all listed children)









def horizontalize(widgetlist, stretch=False):
    """
    takes in a list of widgets and adds them all sequentially to a horizontal layout. Returns the layout
    """
    layout = QHBoxLayout()
    for widget in widgetlist:
        layout.addWidget(widget)
    if stretch:
        layout.addStretch()
    return layout

def makeLabelsSelectable(w):
    els = w.findChildren(QLabel)
    for el in els:
        el.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse | Qt.TextInteractionFlag.TextSelectableByKeyboard)
    return w

def setWsEnabled(ws, enabled=True):
    for w in ws:
        w.setEnabled(enabled)

def applyStyles():
    g.APP.setStyleSheet(g.STYLES)

def show_alert(obj, title, msg):
    dlg = QMessageBox(obj)
    dlg.setWindowTitle(title)
    dlg.setText(msg)
    dlg.exec()

def guess_filename(name):
    """Takes in a name and returns a best guess at the filename
    by stripping all characters other than letters, numbers,
    em-dashes, and underscores and by replacing all blankspace
    with dashes"""
    guess = sub('[^A-Za-z0-9 ]', '', name)  # remove all characters other than a-z, numbers, and spaces
    guess = ' '.join(guess.split())         # convert all sequential blankspace to a single space
    guess = guess.replace(' ', '-')         # replace all spaces with em-dashes
    return guess

def get_path_from_user(win, pathtype):
    """Takes in a parent window and type of path
    Returns a path if one is selected, otherwise returns an empty string"""
    try:
        path = ''
        if pathtype=='session':
            path = QFileDialog.getOpenFileName(win, 'Open session', '', g.SAMPLE_FILE_TYPES)[0]
        elif pathtype=='method':
            path = QFileDialog.getOpenFileName(win, 'Open method', '', g.METHOD_FILE_TYPES)[0]
        elif pathtype=='folder':
            path = QFileDialog.getExistingDirectory(win, "Select a folder")
            
        return path
    except Exception as e:
        print(e)
        
        
        
def get_text(strs, lang):
    """Takes in a dict and a key. Returns dict[key]"""
    return strs[lang]
    
def txt(obj, strings_dict=None, lang=None, s=None):
    """Takes in a PyQt object (QLabel, QAction, etc.) that has a setText() method.
    sets the text of the object to the provided text in the provided language"""
    if not strings_dict:
        return
    if not lang:
        return
        
    t = str(type(obj))
    objs_w_set_text = (str(type(QLabel())), 
                       str(type(QAction())), 
                       str(type(QPushButton())),
                       str(type(QCheckBox())))
    objs_w_set_title = (str(type(QMenu())),
                        str(type(QGroupBox())))
    objs_w_items = (str(type(QComboBox())))

        
    if t in objs_w_set_text:
        s = get_text(strings_dict, lang)  
        if s: obj.setText(s)
    elif t in objs_w_set_title:
        s = get_text(strings_dict, lang)
        if s: obj.setTitle(s)    
    elif t in objs_w_items:
        for i in range(0, obj.count()):
            data = obj.itemData(i)
            s = get_text(strings_dict[data], lang)
            if s:
                obj.setItemText(i, s)
                                    
                                    
                                   
                                    
                                    
def get_rep_num(rep_id):
    return rep_id.split(g.R_REPLICATE_UID_PREFIX)[-1]

def get_run_num(run_id):
    return run_id.split(g.R_RUN_UID_PREFIX)[-1]
    
def get_calc_num(calc_id):
    return calc_id.split(g.C_UID_PREFIX)[-1]
    

def get_data_from_file(path):
    try:
        with open(path, 'r') as file:
            content = file.read()
            data = parse(content)
        return data
    except Exception as e:
        print(e)
        return False

def write_data_to_file(path, data, main=None):
    try:
        with open(path, 'w') as file:                            
            
            options: StringifyOptions = {
                "indentation": 4,
                "trailingCommas": False,
                "output_as_table": lambda tabular_data, path: g.R_DATA_TIME in tabular_data[0] or g.C_RUN_ID in tabular_data[0]
                }
            tab_json_to_write = stringify(data, options)       #   convert dictionary to json string
            file.write(tab_json_to_write)                                       #   write json string to file
            file.close()                                                    #   close the file (to avoid taking up too much memory)
            if main:
                main.update_file_last_modified()
        return True
    except Exception as e:
        print(e)
        return False

    

def remove_data_from_layout(d):
    for run in d[g.S_RUNS]:                 # For each run in data dict
        for rep in run[g.R_REPLICATES]:     #  And for each rep of the run
            rep.pop(g.R_DATA, None)         #   Remove the raw data
            rep.pop(g.R_BACKGROUND, None)   #   Remove raw background data
    return d

def get_next_id(ids, prefix):
        """ Takes in a list of ids, loops through them to find the
        most recent one. Returns the id of the next one, which should be
        one greater than the current. Assumes IDs are of the format:
             [PREFIX]-n
        For example, if the [PREFIX] was 'fulano' the first few would be:
        fulano-1, fulano-2, fulano-3, etc.
        """
        max_id = -1
        for ID in ids:
            num = int(ID.replace(prefix,''))
            if num > max_id:
                max_id = num
        return prefix+str(max_id+1)

def get_ids(data, key):
    '''assumes that data is a dictionary with many key value pairs. Assumes
    that key is a key whose value is a list. Returns the unique IDs of
    every object in the list.'''
    ids = []
    for obj in data[key]:
        ids.append(obj[g.R_UID_SELF])
    return ids
    

def methods_match(m1, m2):
    ''' Takes in two method dicts, m1 and m2
    checks whether they match. If so, returns True,
    if not, returns False'''
    
    keys_to_ignore = [g.M_UID_SELF]   # List all keys to ignore
    for key in m1:                      # Loop thru all keys in m1
        if key not in keys_to_ignore:   # If key is not on ignore list
            if key not in m2:           # if the key from m1 is not in m2
                return False            #   We don't have a match...
            elif m1[key] != m2[key]:    # if the key exists but the values don't match
                return False            #   Still no match...
    return True                         # If we get all the way thru, its a match! 

def get_row_ws(w_parent, i):
    """Accepts:
    - w_parent: a widget that contains a grid layout
    - i: the row, indexed from 0, of interest
    Loops through the w_parent and returns a list of all
    child widgets in row i.
    """
    try:
        row_ws = []
        ws = w_parent.findChildren(QLabel)
        for w in ws:
            if w.property('row') == i:
                row_ws.append(w)
        return row_ws
    except Exception as e:
        print(e)


def get_sample_from_file_data(data, sample_id):
    for sample in data[g.S_SAMPLES]:
        if sample[g.R_UID_SELF] == sample_id:
            return sample
    return False

def get_runs_in_sample(data, sample_id):
    runs_of_sample = []
    for run in data[g.S_RUNS]:
        if run[g.R_UID_SAMPLE] == sample_id:
            runs_of_sample.append(run)
    return runs_of_sample

def get_run_from_file_data(data, run_id):
    
    """ takes in a full dataset dictionary, data, and the uid of the run
    we are seeking, run_id. Loops through all run elements in the data
    looking for one with a matching uid. If found, returns the dictionary
    of that run. Otherwise, returns False."""
    
    for run in data[g.S_RUNS]:          
        if run[g.R_UID_SELF] == run_id: 
            return run
    return False

def get_rep(data, ids):
    """ Takes in:
        - data     Dict.  With structure of .ovs data file
        - ids      Tuple. With structure (run-id, rep-id)
    Gets the run with ID that matches run-id from the data.
    If it finds one, finds the rep whose ID matches rep-id.
    If found, returns the rep dictionary. If not, returns False."""
    runid = ids[0]
    repid = ids[1]
    run = get_run_from_file_data(data, runid)
    if run:
        for rep in run[g.R_REPLICATES]:
            if rep[g.R_UID_SELF] == repid:
                return rep
    return False

def get_all_reps_from_run_id(data, run_id):
    """Takes in either a run_id (str) or a list of run_ids (list).
    Returns a list of all reps of the form [(runid, repid}, (runid,
    repid),...,(runid, repid)]"""
    runlist = run_id
    if type(run_id) == type('str'): # This makes fn back-compatible with calls that
        runlist = [run_id]          # request reps from a single run and just pass the id.

    replist = []
    for run_id in runlist:
        run = get_run_from_file_data(data, run_id)
        for rep in run[g.R_REPLICATES]:
            replist.append((run_id, rep[g.R_UID_SELF]))
    return replist
        

def get_method_from_file_data(data, method_id):

    """ takes in a full sample dataset dictionary, data, and the uid of the method
    we are seeking, method_id. Loops through all method elements in the data
    looking for one with a matching uid. If found, returns the dictionary
    of that method. Otherwise, returns False."""
    if method_id:
        for method in data[g.S_METHODS]:
            if method[g.M_UID_SELF] == method_id:
                return method
    return False

def get_analysis(data, ids):
    """ Takes in:
        - data     Dict.  With structure of .ovs data file
        - ids      Tuple. With structure (run-id, rep-id)
    Gets the analysis for the rep specificed in ids. If no
    analysis present, returns False."""
    rep = get_rep(data, ids)
    if not rep:
        return False
    if not rep[g.R_ANALYSIS]:
        return False
    else:
        return rep[g.R_ANALYSIS]

def get_v_max_abs(step):

    """ takes in a step of the method, and returns the maximum amplitude
    of volutage (always positive) during that step. """

    if step[g.M_TYPE] == g.M_CONSTANT:
        return abs(step[g.M_CONST_V])

    elif step[g.M_TYPE] == g.M_RAMP:
        v0 = abs(step[g.M_RAMP_V1])
        v1 = abs(step[g.M_RAMP_V2])
        return max(v0, v1)

def get_method_duration(steps):
    t = 0
    for step in steps:
        t = t + step[g.M_T]
    return t
        
def get_method_v_extremes(steps):
    v_min = 0
    v_max = 0
    for step in steps:
        if step[g.M_TYPE] == g.M_CONSTANT:
            if step[g.M_CONST_V] < v_min:
                v_min = step[g.M_CONST_V]
            elif step[g.M_CONST_V] > v_max:
                v_max = step[g.M_CONST_V]
        elif step[g.M_TYPE] == g.M_RAMP:
            if step[g.M_RAMP_V1] > step[g.M_RAMP_V2]:
                hi = step[g.M_RAMP_V1]
                lo = step[g.M_RAMP_V2]
            else:
                hi = step[g.M_RAMP_V2]
                lo = step[g.M_RAMP_V1]
            if lo < v_min:
                v_min = lo
            if hi > v_max:
                v_max = hi
    return (v_min, v_max)

def get_method_measurement_bounds(steps):
    signal_bounds = []
    background_bounds = []
    t_tot = 0
    for step in steps:
        t_step = step[g.M_T]
        if step[g.M_DATA_COLLECT] == g.M_DATA_SIGNAL:
            signal_bounds.append((t_tot, t_tot+t_step))
        elif step[g.M_DATA_COLLECT] == g.M_DATA_BACKGROUND:
            background_bounds.append((t_tot, t_tot+t_step))
        t_tot = t_tot+t_step
    return (signal_bounds, background_bounds)

def html_escape(s):
    s = s.replace("&", "&amp;")
    s = s.replace("<", "&lt;")
    s = s.replace(">", "&gt;")
    s = s.replace('"', "&quot;")
    s = s.replace("'", "&#39;")
    return s

def get_relay_text(win, name, i):
    lang = get_lang(win)
    if name == "":
        return get_text(l.MTH_EXTDEV_PLACEHOLDER, lang)+str(i+1)
    return name

def show_warning(win, title, msg):
    parent = win
    confirm = warningMessageBox(parent, title, msg)
    resp = confirm.exec()
    if resp == QMessageBox.StandardButton.Ok:
        return True
    return False


def check_analysis_conflict(win, data, reps_to_change):
    """ Takes in data (current data of sample) and list of reps_to_change in the form
    [(run-x1, rep-y1), (run-x2, rep-y2), ... , (run-xn, rep-xn)]. IF any of the reps that
    are being changed have any analyses, it asks the user what they would like to do
    about it.
    
    Returns:
        (continue, List of calculation in conflict)
    Where
        continue == True if either there are no calculations in conflict OR the user
            wants to delete the conflicting analyses and
        continue == False if the user selects to "cancel" the operation that would have
            produced the conflict.
        List of calculations in conflict is a list of all calcs with conflicts in the form:
            [calc-id1, calc-id2, ... , calc-idn]"""
    lang = get_lang(win)
    
    # Make list of reps that have analyses
    reps_in_conflict = []
    for rep_tuple in reps_to_change:
        rep = get_rep(data, rep_tuple)
        if rep[g.R_ANALYSIS]:
            reps_in_conflict.append(rep_tuple)

    # If no conflict, return true and move on with your life
    if not reps_in_conflict:
        return True, []

    # If there IS a conflict, ask the user about it
    title = get_text(l.DIALOG_DEL_ANLYS_TTL, lang)
    body = get_text(l.DIALOG_DEL_ANLYS_1, lang)
    for task in reps_in_conflict:
        run_n = get_run_num(task[0])
        rep_n = get_rep_num(task[1])
        body = body + '\n   - ' + get_text(l.MAI_TAB_RUN_ABRV, lang)+run_n+', '+get_text(l.MAI_TAB_REP_ABRV, lang)+rep_n
    body = body + get_text(l.DIALOG_DEL_ANLYS_2, lang)
    ok_msg = get_text(l.DIALOG_DEL_ANLYS_OK, lang)
    resp = confirmMessageBox(title, body, lang, ok_msg).exec()

    # If user says 'cancel'
    if resp == QMessageBox.StandardButton.Cancel:
        return False, []

    # If user says 'archive and continue' 
    return True, reps_in_conflict


def check_calc_conflict(win, data, reps_to_change):
    """ Takes in data (current data of sample) and list of reps_to_change in the form
    [(run-x1, rep-y1), (run-x2, rep-y2), ... , (run-xn, rep-xn)]. IF any of the reps that
    are being changed are also present in any calculations, it asks the user what they
    would like to do about it.
    
    Returns:
        (continue, List of calculation in conflict)
    Where
        continue == True if either there are no calculations in conflict OR the user
            wants to archive the conflicting calculations and
        continue == False if the user selects to "cancel" the operation that would have
            produced the conflict.
        List of calculations in conflict is a list of all calcs with conflicts in the form:
            [calc-id1, calc-id2, ... , calc-idn]"""
    
    # Make list of active (unarchived) calcs that use the reps in reps_to_change
    lang = get_lang(win)
    
    calcs_in_conflict = []
    for calc in data[g.S_PROCESSED]:
        if not calc[g.C_ARCHIVED]:
            calc_found = False
            for point in calc[g.C_POINTS]:
                for rep in point:
                    rep_as_tuple = (rep[g.C_RUN_ID], rep[g.C_REP_ID])
                    if rep_as_tuple in reps_to_change:
                        calc_id = calc[g.R_UID_SELF]
                        if not calc_id in calcs_in_conflict:
                            calcs_in_conflict.append(calc_id)
                            calc_found = True
                            break
                if calc_found: break                               
    
    # If no conflict, return true and move on with your life
    if not calcs_in_conflict:
        return True, []

    # If there IS a conflict, ask the user about it
    title = get_text(l.DIALOG_ARCH_CLCS_TTL, lang)
    body = get_text(l.DIALOG_ARCH_CLCS_1, lang)
    for calc in calcs_in_conflict:
        calc_n = get_calc_num(calc)
        body = body + '\n   - ' + get_text(l.CLC_CALC_PREFIX, lang)+calc_n
    body = body + get_text(l.DIALOG_ARCH_CLCS_2, lang)
    ok_msg = get_text(l.DIALOG_ARCH_CLCS_OK, lang)
    resp = confirmMessageBox(title, body, lang, ok_msg).exec()

    # If user says 'cancel'
    if resp == QMessageBox.StandardButton.Cancel:
        return False, []

    # If user says 'archive and continue' 
    return True, calcs_in_conflict

def get_analyzed_value(a, atype):
    """Returns a floating point value from the dict, rep, based on which type
    of analysis, atype, has been given. If there is no analysis for the given
    rep, returns None."""
    
    if not a:
        return None
    if atype == g.C_TYPE_PEAKBASE:
        return a[g.A_PEAK_HEIGHT]
    elif atype == g.C_TYPE_PEAKZERO:
        return a[g.A_PEAK_Y]
    elif atype == g.C_TYPE_SLOPE_L:
        return a[g.A_DERIV_LEFT]
    elif atype == g.C_TYPE_SLOPE_R:
        return a[g.A_DERIV_RIGHT]
    elif atype == g.C_TYPE_SLOPE_AVG:
        return a[g.A_DERIV_MEAN]
    elif atype == g.C_TYPE_AREA:
        return a[g.A_AREA]


def convert_conc_to_file_unit(conc, unit):
    """converts the value (float) in unit units into grams per liter"""
    return conc * g.UNIT_CONV_CONC[unit]

def convert_conc_from_file_unit(conc, unit):
    """converts the value (float) in grams per liter to the requested unit"""
    return conc / g.UNIT_CONV_CONC[unit]

def convert_vol_to_file_unit(vol, unit):
    return vol * g.UNIT_CONV_VOL[unit]

def convert_vol_from_file_unit(vol, unit):
    return vol / g.UNIT_CONV_VOL[unit]


def round_by_unit(value, unit):
    return round(value, unit)

    places = 18                         # start with something arbitrarily high
    for unit in units:
        if g.SF_UNITS[unit] < places:   # grab minimum value of significant figures 
            places = g.SF_UNITS[unit]   #   across all provided units
    return str(round(float(value), places))
    
    
def get_lang(win):
    return win.settings[g.SET_LANG]

def get_settings(win):
    """Retrieves the settings from the parent. Embeds have to call this
    whenever they want their settings. Windows only call it on init"""
    win.settings = win.parent.settings
    
def setup_status_bar(win):
    win.status = win.statusBar()
    win.progress_bar = QProgressBar()
    win.progress_bar.setMinimum(0)
    win.progress_bar.setMaximum(0)
    win.progress_bar.setMaximumWidth(g.SB_PROGRESS_BAR_WIDTH)  # Set a fixed width
    win.progress_bar.setVisible(False)
    win.status.addPermanentWidget(win.progress_bar)
    

def set_prog_on_family(self, isVisible):
    '''Recursive function that sets progress bar on self and all childen
    of self.'''
    self.progress_bar.setVisible(isVisible)
    if type(self.children) == type([]):         # If window hsa children
        for child in self.children:             # loop thru all children               
            set_prog_on_family(child, isVisible)# Call this same method for each child
    
def set_status_on_family(self, msg, duration=False):
    '''Recursive function that sets the msg on to the status bar of self and 
    to the status bars of all childen of self. If duration is passed, the msg
    is set to display for that duration. Otherwise, it is fixed until changed
    or removed.'''
    if duration:
        self.status.showMessage(msg, duration)
    else:
        self.status.showMessage(msg)
    if type(self.children) == type([]):                 # If window hsa children
        for child in self.children:                     # loop thru all children               
            set_status_on_family(child, msg, duration)  # Call this same method for each child   


# Classes!

class QVLine(QFrame):
    def __init__(self):
        super(QVLine, self).__init__()
        self.setFrameShape(QFrame.Shape.VLine)
        self.setFrameShadow(QFrame.Shadow.Sunken)

class QHLine(QFrame):
    def __init__(self):
        super(QHLine, self).__init__()
        self.setFrameShape(QFrame.Shape.HLine)
        self.setFrameShadow(QFrame.Shadow.Sunken)

class saveMessageBox(QMessageBox):
    def __init__(self, lang):                       
        super().__init__()

        # set text for save message
        self.setWindowTitle(get_text(l.DIALOG_DISC_TTL, lang)) 
        self.setText(get_text(l.DIALOG_DISC_MSG, lang))
        self.setStandardButtons(QMessageBox.StandardButton.Save | QMessageBox.StandardButton.Discard | QMessageBox.StandardButton.Cancel)

        # customize button language text for multi-language support
        but_save = self.button(QMessageBox.StandardButton.Save)
        but_save.setText(get_text(l.DIALOG_DISC_BUT_SAVE, lang))
        but_disc = self.button(QMessageBox.StandardButton.Discard)
        but_disc.setText(get_text(l.DIALOG_DISC_BUT_DISC, lang))
        but_canc = self.button(QMessageBox.StandardButton.Cancel)
        but_canc.setText(get_text(l.DIALOG_DISC_BUT_CNCL, lang))

class confirmMessageBox(QMessageBox):
    def __init__(self, title, body, lang, ok_txt='Ok'):
        super().__init__()

        #set text
        self.setWindowTitle(title)
        self.setText(body)
        self.setStandardButtons(QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel)

        but_ok = self.button(QMessageBox.StandardButton.Ok)
        but_ok.setText(ok_txt)
        but_canc = self.button(QMessageBox.StandardButton.Cancel)
        but_canc.setText(get_text(l.CANCEL,lang))
        
class warningMessageBox(QMessageBox):
    def __init__(self, parent, title, msg):
        lang = get_lang(parent)
        super().__init__()
        self.setWindowTitle(title) 
        self.setText(msg)
        self.setStandardButtons(QMessageBox.StandardButton.Cancel | QMessageBox.StandardButton.Ok)

        # customize button language text for multi-language support
        but_canc = self.button(QMessageBox.StandardButton.Cancel)
        but_canc.setText(get_text(l.DIALOG_WARN_FIX, lang))
        but_save = self.button(QMessageBox.StandardButton.Ok)
        but_save.setText(get_text(l.DIALOG_WARN_IGNORE, lang))
        
      
class alertMessageBox(QMessageBox):
    def __init__(self, title, msg):
        super().__init__()
        self.setWindowTitle(title)
        self.setText(msg)
        self.setStandardButtons(QMessageBox.StandardButton.Ok)
        
class reloadMessageBox(QMessageBox):
    def __init__(self, title, msg):
        super().__init__()
        self.setWindowTitle(title) 
        self.setText(msg)
        self.setStandardButtons(QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Discard)

        # customize button language text for multi-language support
        but_ok = self.button(QMessageBox.StandardButton.Ok)
        but_ok.setText("Reload")
        but_canc = self.button(QMessageBox.StandardButton.Discard)
        but_canc.setText("Close")

class locateFileMessageBox(QMessageBox):
    def __init__(self, title, msg):
        super().__init__()
        self.setWindowTitle(title) 
        self.setText(msg)
        self.setStandardButtons(QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Discard)

        # customize button language text for multi-language support
        but_ok = self.button(QMessageBox.StandardButton.Ok)
        but_ok.setText("Locate file")
        but_canc = self.button(QMessageBox.StandardButton.Discard)
        but_canc.setText("Close")       

class confirmDeleteInputDialog(QInputDialog):
    '''A dialog for confirming deletion that requires
    the user to type 'DELETE' in their language to
    confirm. The 'Ok' button doesn't activate until the
    valid string has been exactly entered. If 'Cancel'
    or the 'X' button are pressed, it returns False. If the
    correct deletion string is typed, returns True.'''
    
    def __init__(self, parent, title, msg): 
        super().__init__()
        self.parent = parent
        self.lang = get_lang(self.parent)
        self.setWindowTitle(title)
        self.setLabelText(msg)
        self.setCancelButtonText(get_text(l.CANCEL, self.lang))
        self.setOkButtonText(get_text(l.DIALOG_OK, self.lang))
        
        self.btnStyleActive = 'QPushButton {background-color: #FAFAFA; color: #111111;}'
        self.btnStyleInactive = 'QPushButton {background-color: #DDDDDD; color: #6F6F6F;}'
        
        self.okBtn, self.cancelBtn = self.findChildren(type(QPushButton()))
        
        self.activate_btn(self.cancelBtn)
        self.deactivate_btn(self.okBtn)
        
        self.textValueChanged.connect(self.validate)

    def deactivate_btn(self, btn):
        btn.setEnabled(False)
        btn.setStyleSheet(self.btnStyleInactive)
    
    def activate_btn(self, btn):
        btn.setEnabled(True)
        btn.setStyleSheet(self.btnStyleActive)
        
    def validate(self):
        if self.textValue() == get_text(l.DIALOG_DEL_KEY, self.lang):
            self.activate_btn(self.okBtn)
        else:
            self.deactivate_btn(self.okBtn)
    

    
        
        
    '''def event(self, event):
        print(event.type())
        event.accept()
        return False'''
        
    
    
