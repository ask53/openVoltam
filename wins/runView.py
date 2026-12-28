"""
runView.py

This file defines a class WindowRunView which creates a window
object that lets the user view and control the run. It follows
the following algorithm:

1. Connect to device
2. Run the run in the file (accessed at self.parent.path) and
    determined by the argument run_uid
3. For each replicate:
    a. Shows the number of the current replicate and total # of reps
    b. Shows realtime graphs of the voltage being applied and the
    current being measured
    c. Shows status of step/run and prompts user for any needed
    input (save/delete, stop run, restart run, etc.)
4. At end of complete run (all replicates complete), saves
    all data to file. 
    
"""
#import sys

from global_scripts import ov_globals as g
from global_scripts import ov_lang as l
from global_scripts.ov_functions import *

from ast import literal_eval
import threading
from queue import SimpleQueue as Queue
import time

from devices.supportedDevices import devices as DEVICES
from embeds.runPlots import RunPlots
from embeds.voltamOGram import VoltamogramPlot

from PyQt6.QtCore import QProcess, QEvent, QDateTime
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QStackedLayout,
    QPushButton,
    QTextEdit,
    QTabWidget,
    QSplitter
)

class WindowRunView(QMainWindow):
    def __init__(self, parent, tasks):
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.parent = parent
        setup_status_bar(self)                  # inits status bar, sets up progress bar
        self.tasks = tasks
        self.current_task = 0
        self.port = ""
        self.process = None
        self.steps = False
        self.dt = 0
        self.method = False
        self.time_completed = None
        self.running_flag = False
        self.relays_enabled = True
        self.relays = []
        self.ws_relay = []
        self.stopped = False
        self.done = False
        self.force_close = False
        self.settings = self.parent.settings
        
        self.q = Queue()
        
        lang = get_lang(self)
        
        # Stacked layout in upper left
        self.msg_box = QStackedLayout()
        self.msg_box_container = QWidget()
        self.msg_box_container.setLayout(self.msg_box)
        self.msg_box_container.setObjectName('msg_container')

        # Stacked item 0: blank
        self.msg_box.addWidget(QWidget())

        # Stacked item 1: Pre-run (**DEFAULT**)
        self.but_start_run = QPushButton('')
        self.but_start_run.clicked.connect(self.start_run)
        self.msg_box.addWidget(self.but_start_run)
        self.msg_box.setCurrentIndex(1)

        # Stacked item 2: Device not connected
        self.lbl_disconnected = QLabel('')
        self.lbl_disconnected.setWordWrap(True)
        self.but_disconnected = QPushButton('')
        self.but_disconnected.clicked.connect(self.try_again)
        v1 = QVBoxLayout()
        v1.addWidget(self.lbl_disconnected)
        v1.addWidget(self.but_disconnected)
        w = QWidget()
        w.setLayout(v1)
        w.setObjectName('error')
        self.msg_box.addWidget(w)

        # Stacked item 3: Error during run
        self.lbl_error_in_run = QLabel('')
        self.lbl_error_in_run.setWordWrap(True)
        self.but_er_save = QPushButton('')
        self.but_er_next = QPushButton('')
        self.but_er_try_agian = QPushButton('')
        self.but_er_save.clicked.connect(self.next_run_with_save)
        self.but_er_next.clicked.connect(self.next_run_save_nothing)
        self.but_er_try_agian.clicked.connect(self.try_again)
        v1 = QVBoxLayout()
        v1.addWidget(self.lbl_error_in_run)
        v1.addWidget(self.but_er_save)
        v1.addWidget(self.but_er_next)
        v1.addWidget(self.but_er_try_agian)
        w = QWidget()
        w.setLayout(v1)
        w.setObjectName('error')
        self.msg_box.addWidget(w)

        # Stacked item 4: Error during save
        self.lbl_error_in_save = QLabel('')
        self.lbl_error_in_save.setWordWrap(True)
        self.but_save_er_save = QPushButton('')
        self.but_save_er_skip = QPushButton('')
        self.but_save_er_save.clicked.connect(self.next_run_with_save)
        self.but_save_er_skip.clicked.connect(self.skip_save)
        v1 = QVBoxLayout()
        v1.addWidget(self.lbl_error_in_save)
        v1.addWidget(self.but_save_er_save)
        v1.addWidget(self.but_save_er_skip)
        w = QWidget()
        w.setLayout(v1)
        w.setObjectName('error')
        self.msg_box.addWidget(w)

        # Stacked item 5: All done.
        self.lbl_done = QLabel('')
        self.lbl_done.setWordWrap(True)
        self.but_analyze = QPushButton('')
        self.but_analyze.clicked.connect(self.analyze)
        self.but_done = QPushButton('')
        self.but_done.clicked.connect(self.close)
        v1 = QVBoxLayout()
        v1.addWidget(self.lbl_done)
        v1.addWidget(self.but_analyze)
        v1.addWidget(self.but_done)
        w = QWidget()
        w.setLayout(v1)
        w.setObjectName('success')
        self.msg_box.addWidget(w)

        # Stacked item 6: Error with potentiostat configuration.
        self.lbl_error_dev_config = QLabel('')
        self.lbl_error_dev_config.setWordWrap(True)
        self.lbl_error_dev_config_msg = QLabel()
        self.but_err_def_config_next = QPushButton("Continue")
        self.but_err_def_config_done = QPushButton("Exit without saving")
        self.but_err_def_config_next.clicked.connect(self.next_run_with_save)
        self.but_err_def_config_done.clicked.connect(self.close)
        v1 = QVBoxLayout()
        v1.addWidget(self.lbl_error_dev_config)
        v1.addWidget(self.lbl_error_dev_config_msg)
        v1.addWidget(self.but_err_def_config_next)
        v1.addWidget(self.but_err_def_config_done)
        w = QWidget()
        w.setLayout(v1)
        w.setObjectName('error')
        self.msg_box.addWidget(w)

        # Stacked item 7: Error with re/setting a relay.
        self.lbl_pins_error = QLabel('')
        self.lbl_pins_error.setWordWrap(True)
        self.but_pins_repeat = QPushButton('')
        self.but_no_relays = QPushButton('')
        self.but_pins_continue = QPushButton('')
        self.but_pins_repeat.clicked.connect(self.try_again)
        self.but_no_relays.clicked.connect(self.toggle_relays_and_repeat)
        self.but_pins_continue.clicked.connect(self.next_run_with_save)
        v1 = QVBoxLayout()
        v1.addWidget(self.lbl_pins_error)
        v1.addWidget(self.but_pins_repeat)
        v1.addWidget(self.but_no_relays)
        v1.addWidget(self.but_pins_continue)
        w = QWidget()
        w.setLayout(v1)
        w.setObjectName('error')
        self.msg_box.addWidget(w)
       
        # Run details  
        self.run_details = QTextEdit()
        self.run_details.setReadOnly(True)
        self.set_run_details()

        self.ext_dev_info = QTextEdit()
        self.ext_dev_info.setReadOnly(True)

        self.info_tab_box = QTabWidget()
        self.info_tab_box.addTab(self.run_details, '')
        self.info_tab_box.addTab(self.ext_dev_info, '')
     
        # Stop button
        self.but_stop_run = QPushButton('')
        self.but_stop_run.clicked.connect(self.stop_run)
        ######### KEEPING THIS BUTTON GREYED OUT UNTIL IT WORKS!
        #
        self.but_stop_run.setEnabled(False)
        #
        ##############################
        
        # Init realtime and voltamogram plots
        self.graphs = RunPlots(self)
        self.voltamogram = VoltamogramPlot(self, title=True)
        self.set_voltamogram()

        # Layout widgets on the window
        v_left = QVBoxLayout()

        h_split = QSplitter()
        h_split.setChildrenCollapsible(False)

        v_left.addWidget(self.msg_box_container)
        v_left.addWidget(self.info_tab_box)
        v_left.addWidget(self.but_stop_run)

        w_left = QWidget()
        w_left.setLayout(v_left)

        h_split.addWidget(w_left)
        h_split.addWidget(self.graphs)
        h_split.addWidget(self.voltamogram)


        #############################
        #   Status bar messaging    #
        #############################

        # Count
        self.count_status_lbl1 = QLabel('')
        self.count_status = QLabel('...')               # stored to self for access later
        self.count_status_lbl2 = QLabel('')
        count_status_lbl3 = QLabel(str(len(self.tasks)))


        #Init relays
        (run_id, rep_id) = self.tasks[0]
        run = get_run_from_file_data(self.parent.data, run_id)
        method = get_method_from_file_data(self.parent.data, run[g.R_UID_METHOD])
        devs = method[g.M_EXT_DEVICES]
        for dev in devs:
            self.relays.append(dev)
                
        self.set_text()
        
        # Lay out status bar "permanent" widgets to show relay status and task counter
        h2 = QHBoxLayout()
        for relay_lbls in self.ws_relay:     # Add relay stuff
            h2.addWidget(relay_lbls[0])
            h2.addWidget(relay_lbls[1])
            h2.addWidget(QVLine())
        h2.addWidget(self.count_status_lbl1) # Add task n of N label
        h2.addWidget(self.count_status)
        h2.addWidget(self.count_status_lbl2)
        h2.addWidget(count_status_lbl3)
        
        w_perm_status = QWidget()
        w_perm_status.setLayout(h2)
        self.status.addPermanentWidget(w_perm_status)

        self.setCentralWidget(h_split)

    #########################################
    #                                       #
    #   Start run function                  #
    #                                       #
    #########################################

    def start_run(self):
        try:
            lang = get_lang(self)
            if self.current_task < len(self.tasks):
                if not self.process:
                    self.msg_box.setCurrentIndex(0)
                    (self.run_id, self.rep_id) = self.tasks[self.current_task]
                    self.run = get_run_from_file_data(self.parent.data, self.run_id)
                    self.method = get_method_from_file_data(self.parent.data, self.run[g.R_UID_METHOD])      
                    self.steps = self.get_steps(self.method)
                    if not self.relays_in_steps(self.steps):
                        self.relays_enabled = False
                    self.dt = self.method[g.M_SAMPLE_FREQ]
                    i_max = self.method[g.M_CURRENT_RANGE]

                    # Reset graphs
                    self.graphs.init_plot(self.method)

                    # set pre-run variables
                    [self.t, self.v, self.I] = [[],[],[]]
                    self.current_step_index = 0
                    self.t_prev = -1
                    self.t_to_add = 0
                    self.error_run_msg = ''
                    self.error_run_flag = False
                    self.data_storage_complete_flag = False
                    
                    # Setup some flags at beginning of run
                    self.running_flag = True
                    self.data_saved_flag = False

                    # Empty the queue
                    self.empty_q()
                    
                    # Display the details of the upcoming run to the user
                    self.set_run_details()

                    # Get list of GPIO pins for specific device
                    this_device = next((device for device in DEVICES if device['name'] == self.run[g.R_DEVICE]), None)
                    relay_pins = this_device['gpio']

                    # Setup and start interrupt to retreive and plot data (this should end after last data from run is saved)
                    thread = threading.Thread(target=self.interrupt_data_getter) 
                    thread.daemon = True                            # interrupt ends when the start_run() fn returns
                    thread.start()

                    # Initiate and begin external process (that I/Os with potentiostat
                    self.process = QProcess()
                    self.process.readyReadStandardOutput.connect(self.handle_stdout)
                    self.process.readyReadStandardError.connect(self.handle_stderr)
                    self.process.stateChanged.connect(self.handle_state)
                    self.process.finished.connect(self.handle_finished)

                    self.status.showMessage(get_text(l.RUN_STTS_RUNNING, lang))
                    self.count_status.setText(str(self.current_task+1))

                    if g.PROC_RUN_FROM == g.PROC_RUN_FROM_PYTHON:
                        self.process.start(g.PROC_PYTHON_CMD, [g.PROC_SCRIPT_PYTHON, g.PROC_TYPE_RUN, str(self.dt), i_max, str(self.steps), self.port, str(self.relays_enabled), str(relay_pins)])
                    else:
                        self.process.start(g.PROC_SCRIPT, [g.PROC_TYPE_RUN, str(self.dt), i_max, str(self.steps), self.port, str(self.relays_enabled), str(relay_pins)])



        except Exception as e:
            print('you are here!')
            print(e)

    def set_run_details(self):
        lang = get_lang(self)
        if self.running_flag:       # If we are currently running something
            

            rep = get_rep(self.parent.data, self.tasks[self.current_task])
            run_num = get_run_num(self.tasks[self.current_task][0])
            rep_num = get_rep_num(self.tasks[self.current_task][1])
       
            s = '<u>'+get_text(l.RUN_RUN_ABRV, lang)+run_num+', '+get_text(l.RUN_REP_ABRV, lang)+rep_num+'</u><br>'
            s = s + '<b>'+get_text(l.RUN_INFO_TYPE, lang)+'</b>'+get_text(l.RUN_TYPES[self.run[g.R_TYPE]], lang)+'<br>'
            s = s + '<b>'+get_text(l.RUN_INFO_METH, lang)+'</b>'+self.method[g.M_NAME] +'<br><br>'
            
            s = s + '<b>'+get_text(l.RUN_INFO_DVCE, lang)+'</b>'+self.run[g.R_DEVICE]+'<br>'
            s = s + '<b>'+get_text(l.RUN_INFO_RCUR, lang)+'</b>'+self.method[g.M_CURRENT_RANGE]+'<br>'
            s = s + '<b>'+get_text(l.RUN_INFO_FREQ_1, lang)+'</b>'+get_text(l.RUN_INFO_FREQ_2, lang)+str(self.dt)+get_text(l.RUN_INFO_FREQ_3, lang)+'<br><br>'

            note_run = self.run[g.R_NOTES]
            note_rep = rep[g.R_NOTES]
            
            if note_run:
                s = s + '<b>'+get_text(l.RUN_INFO_NOTE_RUN, lang)+'</b>'+note_run+'<br>'
            if note_rep:
                s = s + '<b>'+get_text(l.RUN_INFO_NOTE_REP, lang)+'</b>'+note_rep+'<br>'
        
        elif self.done:             # If a run has completed (with or without errors)
            s = '<u>'+get_text(l.RUN_DONE_TTL, lang)+'</u><br><br>'
            ers = False
            for task in self.tasks:
                rep = get_rep(self.parent.data, task)
                run_num = get_run_num(task[0])
                rep_num = get_rep_num(task[1])
                s = s +'<b>'+get_text(l.RUN_RUN_ABRV, lang)+run_num+', '+get_text(l.RUN_REP_ABRV, lang)+rep_num +'</b>: '
                if rep[g.R_STATUS] == g.R_STATUS_COMPLETE:
                    s = s+' <u>'+get_text(l.RUN_DONE_GOOD, lang)+'</u><br>'
                elif rep[g.R_STATUS] == g.R_STATUS_ERROR:
                    ers = True
                    s = s +' <u>'+get_text(l.RUN_DONE_ER_1, lang)+'</u> '+get_text(l.RUN_DONE_ER_2, lang)+'<br>'
            if not ers:
                s = s + '<br>:)'

            self.run_details.setHtml(s)
            
        else:                       # If the run has not yet begun
            s = '<b>'+get_text(l.RUN_INFO_TSKS, lang)+'</b><br>'
            for task in self.tasks:
                run_num = get_run_num(str(task[0]))
                rep_num = get_rep_num(str(task[1]))
                s = s + get_text(l.RUN_RUN_ABRV, lang)+run_num+', '+get_text(l.RUN_REP_ABRV, lang)+rep_num+'<br>'
        
        self.run_details.setHtml(s)
    
    def set_ext_devices_details(self):
        try:
            lang = get_lang(self)
            
            first_time = False
            if not self.ws_relay:
                first_time = True
            
            (run_id, rep_id) = self.tasks[0]
            run = get_run_from_file_data(self.parent.data, run_id)
            method = get_method_from_file_data(self.parent.data, run[g.R_UID_METHOD])
            devs = method[g.M_EXT_DEVICES]
            this_device = next((device for device in DEVICES if device['name'] == run[g.R_DEVICE]), None)
            relay_pins = this_device['gpio']
            
            if not devs:                                            # if the method has no external devices
                s = '<b>'+get_text(l.RUN_GPIO_NONE, lang)+'</b>'
            else:                                                   # if there are some
                s = '<b>'+get_text(l.RUN_GPIO_TTL, lang)+'</b><br>' #list the pinout!
                for i,dev in enumerate(devs):
                    s = s + str(i+1)+'. \''+relay_pins[i]+'\' --> '+get_text(l.RUN_GPIO_DEV, lang)+dev+'<br>'
                    
                    if first_time:                  # if first time thru, build list!
                        dev_name = dev+': '
                        dev_status = get_text(l.RUN_GPIO_OFF, lang)
                        self.ws_relay.append([QLabel(dev_name),QLabel(dev_status)])
                    else:                           # otherwise, we are updating language, just modify existing entries
                        vals_on = list(l.RUN_GPIO_ON.values())
                        if self.ws_relay[i][1].text() in vals_on:       # Check if current status is ON/OFF
                            dev_status = get_text(l.RUN_GPIO_ON, lang)  # Set matching text in appropriate lang
                        else:
                            dev_status = get_text(l.RUN_GPIO_OFF, lang)
                        self.ws_relay[i][1].setText(dev_status)
            self.ext_dev_info.setHtml(s)
            
        except Exception as e:
            print(e)
            

            

    #########################################
    #                                       #
    #   Run process handlers                #
    #                                       #
    #########################################

    def handle_stdout(self):
        #print('stdout')
        lang = get_lang(self)
        data = self.process.readAllStandardOutput()
        stdout = bytes(data).decode("utf8")
        
        [prefixes, msgs] = self.unpack_msgs(stdout)
        print(stdout)
        for i, prefix in enumerate(prefixes):
            if prefix == g.R_DATA_PREFIX:
                self.q.put(msgs[i])
            elif prefix == g.R_PORT_PREFIX:
                #print('port is:',msgs[i])
                self.port = msgs[i]
            elif prefix == g.R_RELAY_PREFIX:
                try:
                    #rels = literal_eval(msgs[i])
                    [relay, state] = msgs[i].split('-')
                    index = self.relays.index(relay)      
                    state = literal_eval(state)
                    if state:
                        state_lbl = get_text(l.RUN_GPIO_ON, lang)
                    else:
                        state_lbl = get_text(l.RUN_GPIO_OFF, lang)
                    
                    self.ws_relay[index][1].setText(state_lbl)
                        
                except Exception as e:
                    print(e)
            elif prefix == g.R_STATUS_PREFIX:
                pass
                #print(prefix)
                #print(msgs[i])
                # do something with statuses here if you want! 
            else:
                pass
                #print(prefix)
                #print(msgs[i])

    def handle_stderr(self):
        #print('stderr')
        data = self.process.readAllStandardError()
        stderr = bytes(data).decode("utf8")
        print('ERROR PASSED THRU STDERR STREAM')
        print(stderr)
        err = ''
        try:
            err = stderr.split('\r\n')[-2].replace('ValueError: ','')   # Grab error message 
            print(err)
        except:                                                         # if grabbing msg errors, no worries, report error w no message
            pass
        self.error_run_flag = True
        self.error_run_msg = err
        
                                                    #   typically by a return/newline (\r\n)
    def handle_state(self, state):
        return

    def handle_finished(self):
        self.time_completed = QDateTime.currentDateTime().toString(g.DATETIME_STORAGE_FORMAT)
        self.status.showMessage('')
        
        if self.stopped:
            return
            ##########################
            #
            # Do stopped stuff here!
            #
            #
            #
            ##########################
        try:  
            lang = get_lang(self)
            self.process = None                         # these two lines must be in this order, because running_flag==False
            self.running_flag = False                   #   is a precondition for the interrupt to begin the save process
            while not self.data_storage_complete_flag:  # Wait here until data is saved, before removing reference to process
                time.sleep(0.25)

            if self.error_run_flag:     # If there was an error during this run
                self.status.showMessage(get_text(l.RUN_STTS_ERROR, lang))
                if self.error_run_msg == g.R_ERROR_NO_CONNECT:      # if the error was a failure to connect
                    self.msg_box.setCurrentIndex(2)
                elif self.error_run_msg == g.R_ERROR_VMAX_TOO_HIGH:             # if the error is that method is incompatible with device
                    txt(self.lbl_error_dev_config_msg, l.RUN_ERR_6_VMAX, lang)  # Important safety check in case person selects incorrect device on run config
                    self.msg_box.setCurrentIndex(6)
                elif self.error_run_msg == g.R_ERROR_SET_RELAY:    # there was an error setting a relay
                    self.msg_box.setCurrentIndex(7)
                else:                                               # assume error during the run, likely cable issue
                    self.msg_box.setCurrentIndex(3)
                
            else:                                       # If run completed withou an error
                self.status.showMessage(get_text(l.RUN_STTS_SAVING, lang))    # ...This will only appear if we sort out async saves here....oh well. ####
                self.synchronous_data_save()
                
            
        except Exception as e:
            print(e)


    def message(self, s):
        self.run_details.append(s)

    def unpack_msgs(self, str_bundle):
        try:
            prefixes = []
            messages = []
            str_msgs = str_bundle.split('\r\n')
            for s in str_msgs:
                prefixes.append(s[0:len(g.R_DATA_PREFIX)])
                messages.append(s[len(g.R_DATA_PREFIX):len(s)])
            return [prefixes, messages]
        except Exception as e:
            print(e)

    
        

        



    def empty_q(self):
        while not self.q.empty():   # As long as there is any data in queue                    
            self.q.get()            # Pop the next item!



    #########################################
    #                                       #
    #   Functions for msg_box buttons       #
    #                                       #
    #########################################
    
    def try_again(self):
        self.msg_box.setCurrentIndex(0)
        self.start_run()
        
    def next_run_with_save(self):
        self.msg_box.setCurrentIndex(0)
        self.synchronous_data_save()

    def next_run_save_nothing(self):
        self.msg_box.setCurrentIndex(0)
        [self.t, self.v, self.I] = [[],[],[]]
        self.synchronous_data_save()

    def skip_save(self):
        self.msg_box.setCurrentIndex(0)
        self.go_to_next_step()

    def toggle_relays_and_repeat(self):
        self.relays_enabled = False
        self.try_again()

    #########################################
    #                                       #
    #   Functions for voltam-o-gram         #
    #                                       #
    #   1. set_voltamogram                  #
    #   2. update_voltamogram               #
    #                                       #
    #########################################
    
    def set_voltamogram(self):
        run_id = self.tasks[0][0]                   # get run info
        run = get_run_from_file_data(self.parent.data, run_id)
        sample_id = run[g.R_UID_SAMPLE]             # get sample run is attached to
        method_id = run[g.R_UID_METHOD]             # get method from run
        
        runs_to_plot = [] 
        for run in self.parent.data[g.S_RUNS]:      # find all runs with matching method and sample
            if run[g.R_UID_METHOD] == method_id and run[g.R_UID_SAMPLE] == sample_id:
                runs_to_plot.append(run)
                                                    # plot the found runs!
        self.voltamogram.plot_runs(runs_to_plot, showsmoothed=True, showraw=False,
                                       color='grey', legend=False)

    def update_voltamogram(self, task):
        try:
            print(task)
            self.voltamogram.plot_reps([task], showsmoothed=True, showraw=False,
                                       color='black', legend=False)
        except Exception as e:
            print(e)
        

    #########################################
    #                                       #
    #   Functions for async save            #
    #                                       #
    #########################################

    def synchronous_data_save(self):
        try:
            lang = get_lang(self)
            data = get_data_from_file(self.parent.path)
            task = self.tasks[self.current_task]
            rep = get_rep(data, task)
            if self.error_run_flag:
                rep[g.R_STATUS] = g.R_STATUS_ERROR
            else:
                rep[g.R_STATUS] = g.R_STATUS_COMPLETE
            rep[g.R_TIMESTAMP_REP] = self.time_completed
            try:
                (new_signal, new_background) = self.raw_data_to_dict()
                rep[g.R_DATA] = new_signal
                rep[g.R_BACKGROUND] = new_background
            except Exception as e:
                print(e)

            write_data_to_file(self.parent.path, data, main=self.parent)
            self.update_voltamogram(task)
            data = remove_data_from_layout(data)
            self.parent.data = data
            self.parent.update_win()
            self.status.showMessage(get_text(l.RUN_STTS_COMPLETE, lang))
            self.go_to_next_step()
            

        except Exception as e:
            self.msg_box.setCurrentIndex(4) # if save error, alert the user!
            print(e)

    def go_to_next_step(self):
        self.current_task = self.current_task + 1
        if self.current_task < len(self.tasks):
            self.start_run()
        else:
            self.all_done()
            
    def all_done(self):
        self.done = True
        self.set_run_details()
        self.msg_box.setCurrentIndex(5)
        

        
        

        
        
    # STUFF FOR ASYNC SAVE...REHAB THIS SOMEDAY?
    '''self.status.showMessage('Saving run...')
        self.parent.start_async_save(g.SAVE_TYPE_REP_WITH_DATA,
                                     [self.tasks[self.current_task], newRep],
                                     onSuccess=self.after_save_success,
                                     onError=self.after_save_error)'''

    '''def after_save_success(self):
        print('saved successfully!')

    def after_save_error(self):
        print('save ErR0r!')'''
    ##########################

                         
    



     

            

        
    def stop_run(self): ################### WORK THIS OUT SO THAT IT ACTUALLY WORKS RELIABLY WITHOUT CRASHING THE PROGRAM!!!!
        try:
            if self.process:
                self.stopped = True
                self.running_flag = False
                self.process.kill()
                self.process = None
                # Display message that allows user to resume from start of active run
                #
                #
        except Exception as e:
            print(e)
            
    def get_steps(self, method):
        """
        Takes this method and
        figures out when each relay should be turned on/off, creating a new array entry
        (separate step) for modifying the state of each relay. Makes sure all relays are
        off at the end of the run. Returns a list of steps where each step either changes
        the state of a relay or does a run on the potentiostat.
        """

        new_method = []
        relay_on = []
        for relay in self.relays:
            relay_on.append(False)
        
        for step in method[g.M_STEPS]:
            
            for i, relay in enumerate(self.relays):
                if not relay_on[i] and i in step[g.M_RELAYS_ON]:     # if the relay is OFF and needs to be ON for this step
                    new_method.append({                 # append a step to the method turning this relay ON
                        g.M_TYPE: g.M_RELAY_STEP,
                        g.M_RELAY_NAME: relay,
                        g.M_RELAY_INDEX: i,
                        g.M_RELAY_STATE: True})
                    relay_on[i] = True
                elif relay_on[i] and not i in step[g.M_RELAYS_ON]:   # if the relay is ON and needs to be OFF for this step
                    new_method.append({                 # append a step to the method turning this relay OFF
                        g.M_TYPE: g.M_RELAY_STEP,
                        g.M_RELAY_NAME: relay,
                        g.M_RELAY_INDEX: i,
                        g.M_RELAY_STATE: False})
                    relay_on[i] = False
            new_method.append(step)                     # then append the step itself
        for i, relay in enumerate(self.relays):          # at end, add steps for turning off all relays as needed
            if relay_on[i]:
                new_method.append({
                    g.M_TYPE: g.M_RELAY_STEP,
                    g.M_RELAY_NAME: relay,
                    g.M_RELAY_INDEX: i,
                    g.M_RELAY_STATE: False})

        return new_method

    def relays_in_steps(self, steps):
        for step in steps:
            if step[g.M_TYPE] == g.M_RELAY_STEP:
                return True      
        return False
        
    def raw_data_to_dict(self):
        # figure out which data to actually keep
        t = []
        collects_signal = []
        collects_background = []
        
        for step in self.steps:
            if step[g.M_TYPE] != g.M_RELAY_STEP:
                if not t:
                    t0 = 0
                    t1 = step[g.M_T]
                else:
                    t0 = t[-1]
                    t1 = t[-1]+step[g.M_T]

                t.append(t0)
                t.append(t1)

                ############################################################# HERE MODIFY THIS TO INCLUDE SIGNAL AND BACKGROUND ALIGNMENT
                
                if step[g.M_DATA_COLLECT] == g.M_DATA_SIGNAL:
                    collects_signal.append((t0,t1))
                if step[g.M_DATA_COLLECT] == g.M_DATA_BACKGROUND:
                    collects_background.append((t0,t1))
            

        # only store for saving the data that the user has asked to save
        data = []
        background = []
        for i, t in enumerate(self.t):
            for collect_signal in collects_signal:
                if t >= collect_signal[0] and t <= collect_signal[1]:
                    data.append({g.R_DATA_TIME: round(self.t[i], 4),
                                 g.R_DATA_VOLT: self.v[i],
                                 g.R_DATA_CURR: self.I[i]})
                    break
            for collect_back in collects_background:
                if t >= collect_back[0] and t <= collect_back[1]:
                    background.append({g.R_DATA_TIME: round(self.t[i], 4),
                                 g.R_DATA_VOLT: self.v[i],
                                 g.R_DATA_CURR: self.I[i]})
                    break

                #########################################################################################################
                
        return (data, background)

    #########################################
    #                                       #
    #   Interrupt data getter               #
    #    (and associated functions)         #
    #                                       #
    #   1. interrupt_data_getter            #
    #   2. store_and_graph_from_queue       #
    #   3. graph_new_data                   #
    #   4. store_queued_data                #
    #   5. save_rep_raw_data                #
    #                                       #
    #########################################

    def interrupt_data_getter(self):
        """
        This function is designed to be run as an interrupt and should only be started
        once the run has been initiated and self.running==True.

        As long as the running flag is set, this fn loops every g.R_PLOT_REFRESH_TIME seconds.
        On each loop, if there is data waiting on the queue, calls a function to handle
        that data.

        Once the run is complete, it waits for g.R_POST_RUN_WAIT_TIME to ensure that all
        straggler datapoints are in the queue, then handles the queued  data one last time.

        """
        
        while self.running_flag:          # while run is ongoing
            #print('checking')
            self.store_and_graph_from_queue()   
            time.sleep(g.R_PLOT_REFRESH_TIME)   # (this controls frequency of interrupt)

        time.sleep(g.R_POST_RUN_WAIT_TIME)      # once run is complete, wait a bit to make sure all remaining data is in queue
        self.store_and_graph_from_queue()       # and store and graph all the data remaining in queue
        self.data_storage_complete_flag = True  # Indicate that all data has been stored in RAM and return, ending interrupt thread

    def store_and_graph_from_queue(self):
        while not self.q.empty():                       # and there is some data in queue
            self.store_queued_data() # store the data
        self.graph_new_data()
        
    def graph_new_data(self):
        self.graphs.update_plots(self.t, self.v, self.I)

    def store_queued_data(self):
        a = self.q.get()                                            # Get oldest item from queue
        data_tup = literal_eval(a)                                  # Convert to tuple
        t_now = data_tup[0]                                         # Grab time from tuple
        if t_now < self.t_prev:                                     # If this is the start of a new step
            step = self.method[g.M_STEPS][self.current_step_index]  #   get the current step
            dur = step[g.M_T]                                       #   get expected duration from method
            if dur - self.t_prev < self.dt:                         #   if the last time value reported is less than dt from the duration
                self.t_to_add = self.t_to_add + dur                 #       yay! the duration was pretty accurate!
            else:                                                   #   otherwise
                self.t_to_add = self.t_prev                         #       assume the previous run ended after last timestamp
            self.current_step_index = self.current_step_index + 1   # increment the current step index
            
        t_new = t_now + self.t_to_add
        v_new = data_tup[1]
        I_new = data_tup[2]
        self.t.append(t_now + self.t_to_add)                        # Append values for plotting 
        self.v.append(v_new)
        self.I.append(I_new)                                        # Append tuple to appropriate method list
        self.t_prev = t_now                                         # Store this time as the previous time for next

    













    def analyze(self):
        try:
            self.close()
            
            # Check which reps actually have data
            data = get_data_from_file(self.parent.path)
            for i, rep in reversed(list(enumerate(self.tasks))):
                full_rep = get_rep(data, rep)
                if not full_rep[g.R_DATA]:
                    self.tasks.pop(i)
            if self.tasks:
                self.parent.new_win_analysis(self.tasks)
        except Exception as e:
            print(e)
        
    def set_text(self, lang=None):
        lang = get_lang(self)
        
        # Set window title to "[sample name] | Run viewer"
        d = self.parent.data
        run_id = self.tasks[0][0]
        run = get_run_from_file_data(d, run_id)
        s_name = get_sample_from_file_data(d, run[g.R_UID_SAMPLE])[g.SA_NAME]
        self.setWindowTitle(s_name + ' | ' + get_text(l.RUN_TTL, lang))
        
        # Set voltamogram (embed) text in lang
        self.voltamogram.set_text()
        
        # Set realtime plotter (embed) text
        self.graphs.set_text()
        
        # Finally, set text on this window object's widgets
        txt(self.but_start_run, l.RUN_BGN_BTN, lang)
        txt(self.lbl_disconnected, l.RUN_ERR_2, lang)
        txt(self.but_disconnected, l.RUN_ERR_2_BTN, lang)
        txt(self.lbl_error_in_run, l.RUN_ERR_3, lang)
        txt(self.but_er_save, l.RUN_ERR_3_BTN1, lang)
        txt(self.but_er_next, l.RUN_ERR_3_BTN2, lang)
        txt(self.but_er_try_agian, l.RUN_ERR_3_BTN3, lang)
        txt(self.lbl_error_in_save, l.RUN_ERR_4, lang)
        txt(self.but_save_er_save, l.RUN_ERR_4_BTN1, lang)
        txt(self.but_save_er_skip, l.RUN_ERR_4_BTN2, lang)
        txt(self.lbl_done, l.RUN_DONE, lang)
        txt(self.but_analyze, l.RUN_DONE_BTN1, lang)
        txt(self.but_done, l.RUN_DONE_BTN2, lang)
        txt(self.lbl_error_dev_config, l.RUN_ERR_6, lang)
        txt(self.but_err_def_config_next, l.RUN_ERR_6_BTN1, lang)
        txt(self.but_err_def_config_done, l.RUN_ERR_6_BTN2, lang)
        txt(self.lbl_pins_error, l.RUN_ERR_7, lang)
        txt(self.but_pins_repeat, l.RUN_ERR_7_BTN1, lang)
        txt(self.but_no_relays, l.RUN_ERR_7_BTN2, lang)
        txt(self.but_pins_continue, l.RUN_ERR_7_BTN3, lang)
        
        # Set text in tab-box
        self.info_tab_box.setTabText(0, get_text(l.RUN_TAB0, lang)) #tab0 name
        self.info_tab_box.setTabText(1, get_text(l.RUN_TAB1, lang)) #tab1 name
        self.set_run_details()                                      #content of tab0
        self.set_ext_devices_details()                              
        
        # Stop button
        txt(self.but_stop_run, l.RUN_STOP, lang)                    # button text
        self.but_stop_run.setToolTip(get_text(l.RUN_STOP_TT, lang)) # button tooltip
        
        # Status bar
        txt(self.count_status_lbl1, l.RUN_STTS_TASK, lang)
        txt(self.count_status_lbl2, l.RUN_STTS_OF, lang)
        
        
    def update_win(self):
        """This is necessary for parent window to call this one to update.
        Please do not delete!"""
        return
        
    def event(self, event):                                 # General purpose event handler
        if event.type() == QEvent.Type.ActivationChange:    # Check if the event is changing the activation status of the window
            if self.isActiveWindow():                       #   Check whether the event *activated* the window
                main = self.parent
                welcome = main.parent
                if not fileOkRoutine(welcome, main, self):      # Run routine to check if file is okay
                    return True
        return QMainWindow.event(self, event)               # Forward all events to appropriate QMainWindow event handler
    
    def showEvent(self, event):
        self.parent.setEnabled(False)
        self.parent.set_enabled_children(False)
        self.setEnabled(True)
        event.accept()
        
    def closeEvent(self, event):
        lang = get_lang(self)
        if self.force_close:
            self.accept_close(event)
        elif self.running_flag:
            event.ignore()
            title = get_text(l.DIALOG_ALERT_TTL, lang)
            msg = get_text(l.RUN_CLOSE, lang)
            show_alert(self, title, msg)
        else:
            self.parent.setEnabled(True)
            self.parent.set_enabled_children(True)
            self.accept_close(event)

    def accept_close(self, closeEvent):
        """Take in a close event. Removes the reference to itself in the parent's
        self.children list (so reference can be cleared from memory) and accepts
        the passed event."""
        if self in self.parent.children:
            self.parent.children.remove(self)
        closeEvent.accept()

