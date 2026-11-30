"""
window_runConfig.py

This file defines a class WindowRunConfig which creates a window
object that can be used to set the configuration parameters for a
run. This is broader than sweep_config which just sets the sweep
profile. This window allows the user the select the sweep profile and
set a bunch of other parameters as well.
"""

from global_scripts import ov_globals as g
from global_scripts import ov_lang as l
from global_scripts.ov_functions import *

from embeds.methodPlot import MethodPlot
from devices.supportedDevices import devices

from functools import partial

from PyQt6.QtCore import Qt, QEvent, QDateTime
from PyQt6.QtWidgets import (
    QMainWindow,
    QComboBox,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QStackedLayout,
    QPushButton,
    QSpinBox,
    QScrollArea,
    QDoubleSpinBox,
    QGroupBox,
    QFormLayout,
    QMessageBox,
    QLineEdit
)

# FOR TESTING ONLY ############
import time 
import sys, os
#####################################

class WindowRunConfig(QMainWindow):
    def __init__(self, parent, mode, run_id=False, sample_id=False):
        super().__init__()

        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.parent = parent
        self.mode = mode
        self.run_id = run_id
        self.sample_id = sample_id
     
        self.saved = True
        self.close_on_save = False
        self.force_close = False
        self.settings = None
        get_settings(self)
        lang = get_lang(self)
        
        self.status = self.statusBar()
        
        v1 = QVBoxLayout()
        h1 = QHBoxLayout()
        v2 = QVBoxLayout()
        v3 = QVBoxLayout()

        self.sample_lbl = QLabel('')
        self.sample = QComboBox() 
        for sample in self.parent.data[g.S_SAMPLES]:
            self.sample.addItem(sample[g.SA_NAME], sample[g.R_UID_SELF])
        self.sample.currentIndexChanged.connect(self.sample_changed)

        self.method_lbl = QLabel('')
        self.method = QComboBox()
        for method in self.parent.data[g.S_METHODS]:
            self.method.addItem(method[g.M_NAME], {'type':g.M_FROM_SAMPLE,
                                                   'method': method})
        self.method.currentIndexChanged.connect(self.method_changed)

        self.but_m_load = QPushButton('')
        self.but_m_load.clicked.connect(self.open_method_from_file)

        self.device_lbl = QLabel('')
        self.device = QComboBox()
        for dev in devices:
            self.device.addItem(dev['name'], dev)
        self.device.currentIndexChanged.connect(self.value_changed)
            
        self.run_type_lbl = QLabel('')
        self.run_type = QComboBox()     # Elements are added in self.set_text()
        for i, typ in enumerate(g.R_TYPES):
            text = get_text(l.RCF_TYPE_OPTS[typ], lang)
            data = g.R_TYPES[i]
            self.run_type.addItem(text, data)
        self.run_type.currentIndexChanged.connect(self.run_type_changed)

        self.replicates_lbl = QLabel('')
        self.replicates = QSpinBox()
        self.replicates.setValue(g.RC_REPS_MIN)
        self.replicates.setMinimum(g.RC_REPS_MIN)
        self.replicates.setMaximum(g.RC_REPS_MAX)
        self.replicates.valueChanged.connect(self.reps_changed)
            
        self.graph = MethodPlot()
        graph_area = QScrollArea()
        graph_area.setObjectName('ov-graph-area')
        graph_area.setWidget(self.graph)

        self.but_view_method = QPushButton('')
        self.but_view_method.clicked.connect(self.view_method)

        self.notes_lbl = QLabel('')
        self.notes = QLineEdit()
        self.notes.textEdited.connect(self.value_changed)
        
        # setup stacked layout for options specific to each run type
        self.type_stack = QStackedLayout(self)
        w_blank = QWidget()

        v_sample = QVBoxLayout()
        self.w_sample_sample_vol = QDoubleSpinBox()
        self.w_sample_total_vol = QDoubleSpinBox()
        self.w_sample_sample_vol_lbl = QLabel('')
        self.w_sample_total_vol_lbl = QLabel('')
        v_sample.addLayout(horizontalize([self.w_sample_sample_vol_lbl, self.w_sample_sample_vol],True))
        v_sample.addLayout(horizontalize([self.w_sample_total_vol_lbl, self.w_sample_total_vol], True))
        self.g_sample = QGroupBox('')
        self.g_sample.setLayout(v_sample)

        v_stdadd = QVBoxLayout()
        self.w_stdadd_vol_std = QDoubleSpinBox()
        self.w_stdadd_conc_std = QDoubleSpinBox()
        self.w_stdadd_vol_std_lbl = QLabel('')
        self.stdadd_conc_lbl_pre = 'Standard concentration'
        self.w_stdadd_conc_std_lbl = QLabel(self.stdadd_conc_lbl_pre)
        v_stdadd.addLayout(horizontalize([self.w_stdadd_vol_std_lbl, self.w_stdadd_vol_std], True))
        v_stdadd.addLayout(horizontalize([self.w_stdadd_conc_std_lbl, self.w_stdadd_conc_std], True))
        self.g_stdadd = QGroupBox('')
        self.g_stdadd.setLayout(v_stdadd)

        ws_in_stack = [self.w_sample_sample_vol,
                       self.w_sample_total_vol,
                       self.w_stdadd_vol_std,
                       self.w_stdadd_conc_std]
        for w in ws_in_stack:
            w.valueChanged.connect(self.value_changed)
            w.setRange(0, 999999)
            w.setDecimals(3)
               
        self.type_stack.addWidget(w_blank)
        self.type_stack.addWidget(self.g_sample)
        self.type_stack.addWidget(self.g_stdadd)

        self.but_new = QPushButton('')
        self.but_edit = QPushButton('')
        self.but_view = QPushButton('')

        self.but_new.clicked.connect(self.run_button_clicked)
        self.but_edit.clicked.connect(self.save_changes)
        self.but_view.clicked.connect(self.set_mode_edit)
        
        self.buts = [self.but_new, self.but_edit, self.but_view]

        # Define which widgets are enabled on which modes
        self.ws_for_new = [self.method, self.but_m_load, self.device, self.replicates]
        self.ws_for_edit = [self.sample, self.run_type, self.w_sample_sample_vol, self.w_sample_total_vol,
                             self.w_stdadd_vol_std, self.w_stdadd_conc_std, self.notes]
        self.ws_for_view = [self.but_view_method]
      
        # add widgets to layouts
        v1.addWidget(self.sample_lbl)
        v1.addWidget(self.sample)
        v1.addWidget(self.method_lbl)
        v1.addLayout(horizontalize([self.method, self.but_m_load]))
        v1.addWidget(self.device_lbl)
        v1.addWidget(self.device)
        v1.addWidget(self.run_type_lbl)
        v1.addWidget(self.run_type)
        v1.addLayout(self.type_stack)
        v1.addLayout(horizontalize([self.replicates_lbl, self.replicates], True))
        v1.addLayout(horizontalize([self.notes_lbl, self.notes]))
        v1.addStretch()

        v2.addWidget(graph_area)
        v2.addWidget(self.but_view_method)

        h1.addLayout(v2)
        h1.addLayout(v1)
        
        self.set_text()
        
        w = QWidget()
        w.setLayout(h1)
        self.setCentralWidget(w)

        # If there is a specific run selected, fill out the form with that run's details
        if run_id or sample_id:                  
            self.set_form()

        if self.mode == g.WIN_MODE_NEW:
            self.set_mode_new()
            #self.run_id = False             # if there was a run_id entered to preload values for a new run, forget about it now.
        elif self.mode == g.WIN_MODE_EDIT:
            self.set_mode_edit()
        else:
            self.set_mode_view()

        self.saved = True

        
    #########################################
    #                                       #
    #   Window visualization/layout fns     #
    #                                       #
    #   1. reset_form                       #
    #   2. set_form                         #
    #   3. refresh_graph                    #
    #   4. update_win                       #
    #                                       #
    ######################################### 

    def reset_form(self):                                           # resets Run Config window to all blank values
        self.sample.setCurrentIndex(g.QT_NOTHING_SELECTED_INDEX)
        self.method.setCurrentIndex(g.QT_NOTHING_SELECTED_INDEX)    # set dropdowns to 'nothing selected'
        self.device.setCurrentIndex(g.QT_NOTHING_SELECTED_INDEX)
        self.run_type.setCurrentIndex(g.QT_NOTHING_SELECTED_INDEX)
        self.w_sample_sample_vol.setValue(0)                        # Set all type-dependent values to 0
        self.w_sample_total_vol.setValue(0)
        self.w_stdadd_vol_std.setValue(0)
        self.w_stdadd_conc_std.setValue(0)
        self.replicates.setValue(g.RC_REPS_MIN)                     # set reps to minimum value (1)
        self.notes.setText('')                                      # set notes to an empty string
        self.type_stack.setCurrentIndex(0)                          # set stacked view to the 0th view (blank)
        self.refresh_graph()                                        # refresh the graph pane
        
    def set_form(self):                                             # Sets Run Config window to match values from run with uid
        self.reset_form()
        if self.run_id:
            data = self.parent.data
            run = get_run_from_file_data(data, self.run_id)         # Look for the relevant run, store it if found, else run=False
            if run:                                           
                method = get_method_from_file_data(data, run[g.R_UID_METHOD]) # Look for relevant method, store if found, else method=False
                if method:                                          # If the method is found in the file
                    self.method.setCurrentText(method[g.M_NAME])    # Select that method in the method dropdown
                    self.method_id = method[g.M_UID_SELF]

                self.device.setCurrentText(run[g.R_DEVICE])         # set device menu to value from file
                self.replicates.setValue(len(run[g.R_REPLICATES]))  # set replicates to length of replicate list of run from file
                self.notes.setText(run[g.R_NOTES])                  # set notes to value from file
                

                for i in range(0, self.run_type.count()):           # loop through all the items in the type list            
                    if self.run_type.itemData(i) == run[g.R_TYPE]:  # (list text is in user language) but if list item *data*
                        self.run_type.setCurrentIndex(i)            #   matches the type of run stored in the file, select that
                        self.type_stack.setCurrentIndex(i)          #   entry in both the dropdown list and the following stacked layout
                        break
                                                                    # Then load the data for the relevant section of the stacked layout
                if run[g.R_TYPE] == g.R_TYPE_SAMPLE:                # if this run was the sample
                    self.w_sample_sample_vol.setValue(convert_vol_from_file_unit(run[g.R_SAMPLE_VOL], 'mL'))
                    self.w_sample_total_vol.setValue(convert_vol_from_file_unit(run[g.R_TOTAL_VOL], 'mL'))
                    
                elif run[g.R_TYPE] == g.R_TYPE_STDADD:              # if this run was the standard addition
                    method_unit = method[g.M_UNIT]
                    self.w_stdadd_vol_std.setValue(convert_vol_from_file_unit(run[g.R_STD_ADDED_VOL], 'uL'))
                    self.w_stdadd_conc_std.setValue(convert_conc_from_file_unit(run[g.R_STD_CONC], method_unit))
            self.refresh_graph()                                    # refresh the graph pane
            self.sample_id = run[g.R_UID_SAMPLE]                    # grab the uid of the corresponding sample
        if self.sample_id:
            for i in range(0, self.sample.count()):
                if self.sample.itemData(i) == self.sample_id:
                    self.sample.setCurrentIndex(i)
                    break

    def refresh_graph(self):
        reps = int(self.replicates.value())
        steps = []
        relays = []
        if self.method.currentIndex() != g.QT_NOTHING_SELECTED_INDEX:
            steps = self.method.currentData()['method'][g.M_STEPS]
            relays = self.method.currentData()['method'][g.M_EXT_DEVICES]
        self.graph.update_plot(steps, relays, show_labels=False, reps=reps)

    def update_std_add_vol(self, reset_vol=True):
        lang = get_lang(self)
        if self.method.currentIndex() != g.QT_NOTHING_SELECTED_INDEX:
            method_unit = str(self.method.currentData()['method'][g.M_UNIT])
            pre_text = get_text(l.RCF_CSTD, lang)
            self.w_stdadd_conc_std_lbl.setText(pre_text + ' [' + method_unit + ']')
            if reset_vol:
                self.w_stdadd_conc_std.setValue(0)
            

    def update_win(self):
        if self.mode != g.WIN_MODE_NEW:
            self.set_form()

    #########################################
    #                                       #
    #   Handlers for changed widgets        #
    #                                       #
    #   1. method_changed                   #
    #   2. run_type_changed                 #
    #   3. reps_changed                     #
    #   4. value_changed                    #
    #                                       #
    #########################################

    def sample_changed(self):
        self.value_changed()
        tab_i = self.sample.currentIndex()
        self.parent.tabs.setCurrentIndex(tab_i)
        
    def method_changed(self, i):
        """Resets flag to indicate that the run config has been modified from
        saved version and refreshes graph."""
        self.value_changed()
        self.refresh_graph()
        self.update_std_add_vol()

    def run_type_changed(self, i):
        """Resets flag to indicate that the run config has been modified from
        saved version and toggles stacked layout to appropriate stack."""
        self.value_changed()
        self.type_stack.setCurrentIndex(i)

    def reps_changed(self):
        """Resets flag to indicate that the run config has been modified from
        saved version and refreshes graph."""
        self.value_changed()
        self.refresh_graph()

    def value_changed(self):
        """Generic hanlder: Resets flag to indicate that the run config has
        been modified from saved version."""
        self.saved = False


    #########################################
    #                                       #
    #   Method-related functions            #
    #                                       #
    #   1. open_method_from_file            #
    #   2. view_method                      #
    #                                       #
    #########################################      

    def open_method_from_file(self):
        path = get_path_from_user(self, 'method')
        if not path:
            return
        data = get_data_from_file(path)
        if len(self.parent.data[g.S_METHODS]) > 0 and len(self.parent.data[g.S_METHODS]) == self.method.count():
            self.method.insertSeparator(self.method.count())
        self.method.addItem(data[g.M_NAME], {'type':g.M_FROM_FILE,
                                            'path': path,
                                            'method': data})
        self.method.setCurrentIndex(self.method.count()-1)
        

    def view_method(self):
        try:
            if self.method.currentIndex() != g.QT_NOTHING_SELECTED_INDEX:
                if self.method.currentData()['type'] == g.M_FROM_SAMPLE:    # if method is from an existing run in sample file
                    method_id = self.method.currentData()['method'][g.M_UID_SELF]
                    self.parent.new_win_method_by_id(g.WIN_MODE_VIEW_ONLY, method_id, False)
                else:                                                       # if method is from a separatemethod file
                    path = self.method.currentData()['path']
                    self.parent.new_win_method_by_path(g.WIN_MODE_VIEW_ONLY, path, False)
        except Exception as e:
            print(e)
                

    #########################################
    #                                       #
    #   Saving and validation               #
    #                                       #
    #   1. run_button_clicked               #
    #   2. validate_form                    #
    #   3. method_and_device_compatible     #
    #   4. save_method                      #
    #       5. after_save_method_success    #
    #       6. after_save_method_error      #
    #   7. save_config                      #
    #       8. after_save_config_success    #
    #       9. after_save_config_error      #
    #   10. save_changes                    #
    #       11. after_save_changes_success  #
    #       12. after_save_changes_error    #
    #   13. run_runs                        #
    #                                       #
    #########################################
        
    def run_button_clicked(self):
        if self.parent.process:                 # If parent is running a process (save or load or whatever)
            return                              #   ignore this button click
        form_is_valid = self.validate_form()    # Validate form
        if form_is_valid:   
            self.save_method()                  # Start the save process
                            
    def validate_form(self):
        """ Checks a series of validation criteria on self. If any single criteria is
        not met, an alert is shown to the user and returns False. Thus it only alerts
        user to first criterion that is not met. 
        If all criteria are met, returns True."""
        lang = get_lang(self)

        # Make sure all drop down menus have something selected
        if self.sample.currentIndex() == g.QT_NOTHING_SELECTED_INDEX:
            show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_SMPL, lang))
            return False
        
        if self.method.currentIndex() == g.QT_NOTHING_SELECTED_INDEX:
            show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_METH, lang))
            return False

        elif self.device.currentIndex() == g.QT_NOTHING_SELECTED_INDEX:
            show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_DEVC, lang))
            return False

        if not self.method_and_device_compatible():
            return False

        elif self.run_type.currentIndex() == g.QT_NOTHING_SELECTED_INDEX:
            show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_TYPE, lang))
            return False

        # If relevant, validate the parameters specific to the "sample" type run
        if self.run_type.currentData() == g.R_TYPE_SAMPLE:
            vol_sample = self.w_sample_sample_vol.value()
            vol_total = self.w_sample_total_vol.value()
            if (vol_sample == float(0) or vol_total == float(0)):
                show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_SAM0, lang))
                return False
            elif (vol_sample > vol_total):
                show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_STOT, lang))
                return False
            
        # If relevant, validate the parameters specific to the "standard-addition" type run
        if self.run_type.currentData() == g.R_TYPE_STDADD:
            vol_add = self.w_stdadd_vol_std.value()
            conc = self.w_stdadd_conc_std.value()
            if vol_add == float(0):
                show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_VCC0, lang))
                return False
            elif conc == float(0):
                show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_CCC0, lang))
                return False

        return True

    def method_and_device_compatible(self):
        """This function validates whether the selected method (self.method) and the
        selected device (self.device) are compatible. If not, shows an alert and
        returns False. Otherwise, returns True"""

        lang = get_lang(self)
        
        method = self.method.currentData()['method']
        device = self.device.currentData()
        

        # Check whether selected device has enough general purpose input output pins for this method
        if len(device['gpio']) < len(method[g.M_EXT_DEVICES]):
            show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_GPIO, lang))
            return False

        # Check whether the device is compatible with the method's current range
        if not method[g.M_CURRENT_RANGE] in device['Ires']:
            show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_IRNG, lang))
            return False

        # Check whether the device can handle voltages as large as those called for in the method
        vmin, vmax = get_method_v_extremes(method[g.M_STEPS])
        vmax_abs = max((abs(vmin), abs(vmax)))
        if vmax_abs > device['maxV']:
            show_alert(self, get_text(l.RCF_VLD_TITL, lang), get_text(l.RCF_VLD_VMAX, lang))
            return False

        return True
        

    def save_method(self):
        lang = get_lang(self)
        # grab the most up to date version of the sample data 
        data = self.parent.data
        method_new = self.method.currentData()['method']

        # if this method is already in the file
        for method in data[g.S_METHODS]:                
            if methods_match(method, method_new):       
                self.method_id = method[g.R_UID_SELF]   # grab the id of the stored version and return
                self.status.showMessage(get_text(l.SB_SAVE_METH_GOOD, lang), g.SB_DURATION)
                self.save_config()
                return

        # if this is a brand new method for this sample                                                              
        ids = get_ids(data, g.S_METHODS)                    # get existing method uids      
        self.method_id = get_next_id(ids, g.M_UID_PREFIX)   # generate the next method uid
        method_new[g.M_UID_SELF] = self.method_id           # add that new method uid to this current sweep proile        
        data[g.S_METHODS].append(method_new)                # append the new sweep profile to the old data
        #write_data_to_file(self.parent.path, data)          # write the data back to the file!

        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_METH_STRT, lang))
        self.parent.start_async_save(g.SAVE_TYPE_METHOD_TO_SAMPLE, [method_new], onSuccess=self.after_save_method_success, onError=self.after_save_method_error)
   
    def after_save_method_success(self):
        print('method save SUCCESS')
        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_METH_GOOD, lang), g.SB_DURATION)
        self.save_config()
        
    def after_save_method_error(self):
        print('method save ERROR')
        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_METH_ERRR, lang), g.SB_DURATION_ERROR)       

    def save_config(self):
        self.set_run_id()                       # make sure the correct run id is set 
        new_data = self.get_config_data_dict()  # get data dict without reps
        reps = self.get_replicate_list()        # get reps as a list
        new_data[g.R_REPLICATES] = reps         # add reps list as value to data dict

        print(new_data)
        # Then start the save!   
        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_RC_STRT, lang))
        self.parent.start_async_save(g.SAVE_TYPE_RUN_NEW, [new_data], onSuccess=self.after_save_config_success, onError=self.after_save_config_error)
        print('ASYNC SAVER LAUNCHED!')
        
    def after_save_config_success(self):
        print('AFTERSHAVE SUCCESS!')
        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_RC_GOOD, lang), g.SB_DURATION)
        self.saved = True
        self.run_runs()
           
    def after_save_config_error(self):
        print('AFTERSHAVE eRr0rrr!')
        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_RC_ERRR, lang), g.SB_DURATION_ERROR)

    def save_changes(self):
        if self.parent.process:                     # If there is an ongoing parent process (save, load, run, etc.)
            return                                  #   do nothing (ignore button press)
        elif self.saved:                            # If there are no changes to save
            self.after_save_changes_success()       #   run all-changes-saved routine
            return                                  #   and otherwise do nothing
        form_is_valid = self.validate_form()        # If there are changes to save, validate form
        if form_is_valid:                           # If form is valid:
            # Check if this will mess with any calculations
            reps = get_all_reps_from_run_id(self.parent.data, self.run_id)              
            continue_action, calcs_to_archive = check_calc_conflict(self.parent.data, reps)
            if not continue_action:
                return

            # If the user wants to continue
            new_data = self.get_config_data_dict()  #   get data dict without reps

            cb_suc = self.after_save_changes_success
            cb_err = self.after_save_changes_error
            cb_calc = partial(self.parent.start_async_save, g.SAVE_TYPE_CALCS_ARCHIVE, [True, calcs_to_archive], cb_suc, cb_err)     # get callback to update calc archive status
            lang = get_lang(self)
            self.status.showMessage(get_text(l.SB_SAVE_RC_STRT, lang))                                                                                          #   callback calls run config after save routine on completion
            self.parent.start_async_save(g.SAVE_TYPE_RUN_MOD, [self.run_id, new_data], onSuccess=cb_calc, onError=cb_err)      # run save with callback

    def after_save_changes_success(self):
        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_GOOD, lang), g.SB_DURATION)
        self.saved = True
        if self.close_on_save:
            self.close()
        else:
            self.set_mode_view()
           
    def after_save_changes_error(self):
        lang = get_lang(self)
        self.status.showMessage(get_text(l.SB_SAVE_ERRR, lang), g.SB_DURATION_ERROR)
        self.close_on_save = False

    def run_runs(self):
        tasks = []
        for run in self.parent.data[g.S_RUNS]:
            if run[g.R_UID_SELF] == self.run_id:
                for rep in run[g.R_REPLICATES]:
                    tasks.append((self.run_id, rep[g.R_UID_SELF]))
                break
        self.close()
        self.parent.new_win_view_run(tasks)


    #########################################
    #                                       #
    #   Data preparation functions          #
    #                                       #
    #   1. set_run_id                       #
    #   2. get_config_data_dict             #
    #   3. get_replicate_list               # 
    #                                       #
    #########################################

    def set_run_id(self):
        if self.mode == g.WIN_MODE_NEW:                              # If this is a new run:
            data = self.parent.data                                 #   from up to date data:
            run_ids = get_ids(data, g.S_RUNS)                       #   grab all previous IDs
            self.run_id = get_next_id(run_ids, g.R_RUN_UID_PREFIX)  #   and find the next ID
            
    def get_config_data_dict(self):
        try:
            run = {}    
                
            run[g.R_UID_SELF] = self.run_id
            if self.mode == g.WIN_MODE_NEW:                 # only store time created if this is a new config
                run[g.R_TIMESTAMP] = QDateTime.currentDateTime().toString(g.DATETIME_STORAGE_FORMAT)
            run[g.R_UID_SAMPLE] = self.sample.currentData()
            run[g.R_UID_METHOD] = self.method_id
            run[g.R_DEVICE] = self.device.currentText()
            run[g.R_NOTES] = self.notes.text()              

            run_type = self.run_type.currentData()          # Get the current run type
            run[g.R_TYPE] = run_type                        # Add current run type to dict
            
            if run_type == g.R_TYPE_SAMPLE:                 # If its a sample run, add the relevant parameters   
                run[g.R_SAMPLE_VOL] = convert_vol_to_file_unit(self.w_sample_sample_vol.value(), 'mL')
                run[g.R_TOTAL_VOL] = convert_vol_to_file_unit(self.w_sample_total_vol.value(), 'mL')
            elif run_type == g.R_TYPE_STDADD:               # If its a standard addition run, add the relevant parameters 
                method_unit = str(self.method.currentData()['method'][g.M_UNIT])
                run[g.R_STD_ADDED_VOL] = convert_vol_to_file_unit(self.w_stdadd_vol_std.value(), 'uL')
                run[g.R_STD_CONC] = convert_conc_to_file_unit(self.w_stdadd_conc_std.value(), method_unit)
                
            return run
        except Exception as e:
            print(e)

    def get_replicate_list(self):
        reps = []
        for i in range(0, self.replicates.value()):
            uid_rep = g.R_REPLICATE_UID_PREFIX+str(i)
            rep = {g.R_UID_SELF: uid_rep,
                   g.R_STATUS: g.R_STATUS_PENDING,
                   g.R_TIMESTAMP_REP: '',
                   g.R_NOTES: '',
                   g.R_ANALYSIS: {},
                   g.R_DATA: [],
                   g.R_BACKGROUND: []
                   }
            reps.append(rep)
        return reps


    #########################################
    #                                       #
    #   Mode change functions               #
    #                                       #
    #   1. set_mode_new                     #
    #   2. set_mode_edit                    # 
    #   3. set_mode_view                    #
    #   4. toggle_widget_editability        #
    #   5. set_button_bar                   #
    #                                       #
    #########################################
    
    def set_mode_new(self):
        """Sets window mode to that of a new run configuration"""
        self.mode = g.WIN_MODE_NEW                      # Set the mode flag
        self.toggle_widget_editability()                # enable the appropriate widgets for this mode
        self.set_button_bar(self.but_new)               # Make sure the button specific to this mode is visible
        self.set_title()
        
    def set_mode_edit(self):
        """Sets window mode to editing the configuration of an already-completed run"""
        self.mode = g.WIN_MODE_EDIT                     
        self.toggle_widget_editability()
        self.set_button_bar(self.but_edit)
        self.set_title()  

    def set_mode_view(self):
        """Sets window mode to viewing the configuration of an already-completed run"""
        self.mode = g.WIN_MODE_VIEW_ONLY
        self.toggle_widget_editability()
        self.set_button_bar(self.but_view)
        self.set_title()

    def set_title(self):
        lang = get_lang(self)
        print('setting titles...')
        print(lang)
        
        title = get_text(l.RCF_TITL_BSE, lang) + ' | '
        if self.mode == g.WIN_MODE_NEW:
            title = title + get_text(l.RCF_TITL_NEW, lang)
        elif self.mode == g.WIN_MODE_EDIT:
            title = title + get_text(l.RCF_TITL_EDT, lang)
        elif self.mode == g.WIN_MODE_VIEW_ONLY:
            title = title + get_text(l.RCF_TITL_VIE, lang)
        self.setWindowTitle(title)
            
    def toggle_widget_editability(self):
        """Depending on the current mode, enables/greys-out certain widgets"""
        if self.mode == g.WIN_MODE_NEW:
            to_enable = self.ws_for_new + self.ws_for_edit + self.ws_for_view
            to_not = []
        elif self.mode == g.WIN_MODE_EDIT:
            to_enable = self.ws_for_edit + self.ws_for_view
            to_not = self.ws_for_new
        else:
            to_enable = self.ws_for_view
            to_not = self.ws_for_edit + self.ws_for_new
        for w in to_enable:
            w.setEnabled(True)
        for w in to_not:
            w.setEnabled(False)
    
    def set_button_bar(self, button):
        """Takes in a button widget. Removes all removable buttons from layout, then adds
        button back in at the appropriate spot"""
        for but in self.buts:
            but.setParent(None)
        self.centralWidget().layout().children()[-1].addWidget(button) # Add button to end of right-column layout
   
        
    #########################################
    #                                       #
    #   Window show/hide event handlers     #
    #                                       #
    #   1. event                            # 
    #   2. showEvent                        #
    #   3. closeEvent                       # 
    #   4. accept_close                     #
    #                                       #
    #########################################
    
    def get_settings(self):
        self.settings = self.parent.parent.settings
        
    def set_text(self):
        get_settings(self)
        lang = get_lang(self)
        
        self.set_title()
        txt(self.sample_lbl, l.RCF_SAMP, lang)
        txt(self.method_lbl, l.RCF_METH, lang)
        txt(self.but_m_load, l.RCF_LOAD, lang)
        txt(self.device_lbl, l.RCF_DEVC, lang)
        txt(self.run_type_lbl, l.RCF_TYPE, lang)
        txt(self.replicates_lbl, l.RCF_REPS, lang)
        txt(self.but_view_method, l.RCF_VMTH, lang)
        txt(self.notes_lbl, l.RCF_NOTE, lang)
        txt(self.w_sample_sample_vol_lbl, l.RCF_VSPL, lang)
        txt(self.w_sample_total_vol_lbl, l.RCF_VTOT, lang)
        txt(self.g_sample, l.RCF_GSMP, lang)
        txt(self.w_stdadd_vol_std_lbl, l.RCF_VSTD, lang)
        txt(self.g_stdadd, l.RCF_GSTD, lang)
        txt(self.but_new, l.RCF_BNEW, lang)
        txt(self.but_edit, l.RCF_BEDT, lang)
        txt(self.but_view, l.RCF_BVIE, lang)
        
        for w in (self.sample, self.method, self.device, self.run_type):
            w.setPlaceholderText(get_text(l.RCF_SLCT, lang))
        
        for i, typ in enumerate(g.R_TYPES):             #Run types
           text = get_text(l.RCF_TYPE_OPTS[typ], lang)  
           self.run_type.setItemText(i, text)           # update display text
       
        self.update_std_add_vol(reset_vol=False)        
            
            
        
            
        
    
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    
    def event(self, event):                                 # General purpose event handler
        if event.type() == QEvent.Type.ActivationChange:    # Check if the event is changing the activation status of the window
            if self.isActiveWindow():                       #   Check whether the event *activated* the window
                main = self.parent
                welcome = main.parent
                if not fileOkRoutine(welcome, main, self):      # Run routine to check if file is okay
                    return True
        return QMainWindow.event(self, event)               # Forward all events to appropriate QMainWindow event handler

    def showEvent(self, event):
        try:
            if not self.mode == g.WIN_MODE_VIEW_ONLY:
                self.parent.setEnabled(False)
                self.parent.set_enabled_children(False)
                self.setEnabled(True)
            event.accept()
        except Exception as e:
            print(e)
        
    def closeEvent(self, event):
        if self.force_close:
            self.accept_close(event)
        elif not self.saved and self.mode == g.WIN_MODE_EDIT:
            lang = get_lang(self)
            confirm = saveMessageBox(lang)
            resp = confirm.exec()
            if resp == QMessageBox.StandardButton.Save:
                event.ignore()
                self.close_on_save = True
                self.save_changes()
            elif resp == QMessageBox.StandardButton.Discard:
                self.accept_close(event)
            else:
                event.ignore()  
        else:
            self.accept_close(event)                     

    def accept_close(self, closeEvent):
        """Take in a close event. Removes the reference to itself in the parent's
        self.children list (so reference can be cleared from memory) and accepts
        the passed event."""
        self.parent.setEnabled(True)
        self.parent.set_enabled_children(True)
        if self in self.parent.children:
            self.parent.children.remove(self)
        closeEvent.accept()
