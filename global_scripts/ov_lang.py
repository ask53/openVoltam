"""
lang.py

This is the language file. It contains all the translations of
OpenVoltam EXCEPT for those used in external processes. All 
languages are downloaded together for all users (at least for
now until it becomes prohibitively big!)

To add translations for an additional language:

1. add a key: value pair to LANGS where the key is the name of 
the language in its own language/script and the value is a 
3-character string that will be the key to that language for 
all the rest of the dicts in this file.

2. Add that key to each of the dicts in this file along with
a translation of each string. Done!

"""

from global_scripts import ov_globals as g

LANGS = {'English': 'eng',
        'Español': 'esp'}
        
#################################
#                               #           
#           STATUS BAR          #
#                               #
#################################

# Export
SB_EXPORT_STRT = {'eng': 'Exporting...',
                  'esp': 'Exportando...'}
SB_EXPORT_GOOD = {'eng': 'Export complete',
                  'esp': 'Exportación exitosa'}
SB_EXPORT_WARN = {'eng': 'WARNING: Some reps could not be exported',
                  'esp': 'AVISO: Algunas mediciones no se lograron exportar'}
SB_EXPORT_ERRR = {'eng': 'ERROR: Export could not complete',
                  'esp': 'FALLO: La exportación no se logró'}

# Loading/reading 
SB_LOAD_STRT = {'eng': 'Loading data...',
                'esp': 'Cargando datos...'} 
SB_LOAD_GOOD = {'eng': 'Data loaded',
                'esp': 'Datos cargados'} 
SB_LOAD_ERRR = {'eng': 'ERROR: Data could not be loaded',
                'esp': 'FALLO: Los datos no se lograron cargar'}

# Saving/writing
SB_SAVE_STRT = {'eng': 'Saving...',
                'esp': 'Guardando...'} 
SB_SAVE_GOOD = {'eng': 'Saved',
                'esp': 'Guardada'} 
SB_SAVE_ERRR = {'eng': 'ERROR: Save could not complete',
                'esp': 'FALLO: No se logró guardar'} 
SB_SAVE_ALREADY = {'eng': 'All changes saved',
                   'esp': 'Todos los cambios están guardados'}
# Saving method 
SB_SAVE_METH_STRT = {'eng': 'Saving method...',
                     'esp': 'Guardando método...'} 
SB_SAVE_METH_GOOD = {'eng': 'Method saved',
                     'esp': 'Método guardado'} 
SB_SAVE_METH_ERRR = {'eng': 'ERROR: Method save could not complete',
                     'esp': 'FALLO: No se logró guardar el método'} 

# Saving run configuration
SB_SAVE_RC_STRT = {'eng': 'Saving run configuration...',
                   'esp': 'Guardando configuración de la medición...'} 
SB_SAVE_RC_GOOD = {'eng': 'Run config saved',
                   'esp': 'Configuración guardado'} 
SB_SAVE_RC_ERRR = {'eng': 'ERROR: Run config save could not complete',
                   'esp': 'FALLO: No se logró guardar la configuración'} 
                
# Process general
SB_GNRL_GOOD = {'eng': 'Complete',
                'esp': 'Completado'}
SB_GNRL_EROR = {'eng': 'ERROR: operation did not complete',
                'esp': 'FALLO: la operación no se logró'}
                
#################################
#                               #           
#      Multi-use: BUTTONS       #
#                               #
#################################

SAVE = {'eng': 'Save',
        'esp': 'Guardar'}
SAVE_AS = {'eng': 'Save as',
           'esp': 'Guardar como'}
EDIT = {'eng': 'Edit',
       'esp': 'Editar'}
CANCEL = {'eng': 'Cancel',
          'esp': 'Cancelar'}
TT_NEW = {'eng': 'New',
          'esp': 'Nuevo'}
TT_EDT = {'eng': 'Edit',
          'esp': 'Editar'}
TT_DUP = {'eng': 'Duplicate',
          'esp': 'Duplicar'}
TT_DEL = {'eng': 'Delete',
          'esp': 'Borrar'}
TT_UP = {'eng': 'Raise',
         'esp': 'Subir'}
TT_DOWN = {'eng': 'Lower',
           'esp': 'Bajar'}


#################################
#                               #           
#      Multi-use: DIALOGS       #
#                               #
#################################

# Popup dialog: Alert!
DIALOG_ALERT_TTL = {'eng': 'Alert!',
                    'esp': '¡Alerta!'}
                    
# Popup dialog: Error!
DIALOG_ERROR_TTL = {'eng': 'Error!',
                    'esp': '¡Fallo!'}

# Popup dialog: Close without saving? 
DIALOG_DISC_TTL = {'eng': 'Discard changes?',
                   'esp': '¿Tirar los cambios?'}
DIALOG_DISC_MSG = {'eng': 'Close without saving?',
                   'esp': '¿Cerrar sin guardar los cambios?'}
DIALOG_DISC_BUT_SAVE = SAVE
DIALOG_DISC_BUT_DISC = {'eng': 'Close without saving',
                        'esp': 'Cerrar sin guardar'}
DIALOG_DISC_BUT_CNCL = {'eng': 'Cancel',
                        'esp': 'Cancelar'}

# Popup dialog: Delete                        
DIALOG_DEL_TTL = {'eng': 'Confirm delete',
                      'esp': 'Confirmar borrar'}
DIALOG_DEL_CLC_MSG = {'eng': 'This will permanently delete all selected calculations.\n\nIf you are sure you want to delete, type DELETE below.',
                      'esp': 'Esto borrará todos los cálculos seleccionados de manera permanente.\n\nPara confirmar, favor de teclear BORRAR aquí.'}
DIALOG_DEL_MAI_TTL = {'eng': 'Confirm delete: ',
                      'esp': 'Confirmar borrar: '}
DIALOG_DEL_MAI_REP_MSG = {'eng': 'This will permanently delete all configurations and data associated with the selected runs or replicates.\n\nIf you are sure you want to delete, type DELETE below.',
                          'esp': 'Esto borrará todos los datos vinculados con las mediciones o replicaciones seleccionadsas.\n\nPara confirmar, favor de teclear BORRAR aquí.'}
DIALOG_DEL_MAI_MSG = {'eng': 'This will permanently delete all runs, reps, analysis, calculations, and results associated with sample ',
                      'esp': 'Esto borrará todas lás mediciones, las repeticiones, los cálculos y los resultados de la muestra '}
DIALOG_DEL_MAI_MSG_END = {'eng': '.\n\nIf you are sure, type DELETE below.',
                          'esp': '.\n\nPara confirmarlo, teclear BORRAR aquí.'}

DIALOG_DEL_KEY = {'eng': 'DELETE',  # List of delete key for each language
                  'esp': 'BORRAR'}
                  
# Popup dialog: General
DIALOG_CONFIRM = {'eng': 'Confirm',
                  'esp': 'Confirmar'}
DIALOG_OK = {'eng': 'Ok',
             'esp': 'Aceptar'}
             
# Dialogs for taking action that requires erasing analyses
DIALOG_DEL_ANLYS_OK = {'eng': 'Continue (and delete analyses)',
                       'esp': 'Continuar (y borrar los análisis)'}                       
DIALOG_DEL_ANLYS_TTL = {'eng': 'Erase analyses?',
                        'esp': '¿Borrar los analisis?'}
DIALOG_DEL_ANLYS_1 = {'eng': 'This action changes settings that are used in analyses.\nTo continue with this action requires erasing analyses for the following reps:',
                      'esp': 'Esto cambiará ajustes que se usan en los analisis.\nPara continuar, se requiere que se borre los analisis de las mediciones a continuación:'}
DIALOG_DEL_ANLYS_2 = {'eng': '\nWould you like to continue?',
                      'esp': '\n¿Quiere continuar?'}                      
                        
# Dialogs for taking action that requires archiving calculations
DIALOG_ARCH_CLCS_TTL = {'eng': 'Archive check',
                        'esp': '¿Archivar?'}
DIALOG_ARCH_CLCS_OK = {'eng': 'Continue (and archive calculations)',
                       'esp': 'Continuar (y archivar los cálculos)'}
DIALOG_ARCH_CLCS_1 = {'eng': 'This action modifies replicates that are used in calculations.\nTo continue with this action requires archiving the following calculations:',
                      'esp': 'Esto cambiará mediciones que se usan en cálculos.\nPara continuar,se archivarán los cálculos a continuación:'}
DIALOG_ARCH_CLCS_2 = DIALOG_DEL_ANLYS_2

# Warning popup
DIALOG_WARN_FIX = {'eng': "I'll fix this",
                   'esp': 'Lo voy a arreglar'}
DIALOG_WARN_IGNORE = {'eng': 'Continue as is',
                      'esp': 'Continuar sin cambios'}


#################################
#                               #           
#       Window: WELCOME         #
#                               #
#################################

WEL_TITLE = {'eng': 'OpenVoltam',
            'esp': 'OpenVoltam'}
WEL_INFO = {'eng': "Welcome to <a href='https://github.com/ask53/openVoltam'>OpenVoltam</a>!<br><br>An open source project by <a href='https://www.caminosdeagua.org'>Caminos de Agua</a> and <a href='https://www.iorodeo.com'>IO Rodeo</a><br><br>Version: "+g.VERSION+"<br>Release: "+g.RELEASE,
            'esp': "Bienvenidx a <a href='https://github.com/ask53/openVoltam'>OpenVoltam</a>!<br><br>Un proyecto de fuente abierta creado por <a href='https://www.caminosdeagua.org'>Caminos de Agua</a> y <a href='https://www.iorodeo.com'>IO Rodeo</a><br><br>Versión: "+g.VERSION+"<br>Emitida: "+g.RELEASE}
WEL_SESH = {'eng': 'Lab session',
            'esp': 'Sesión de laboratorio'}
WEL_NEW_SESH = {'eng': 'New session',
            'esp': 'Sesión nueva'}
WEL_OPN_SESH = {'eng': 'Open session',
            'esp': 'Abrir sesión'}
WEL_METH = {'eng': 'Method',
            'esp': 'Método de voltametría'}
WEL_NEW_METH = {'eng': 'New method',
            'esp': 'Método nuevo'}
WEL_OPN_METH = {'eng': 'Open method',
            'esp': 'Abrir método'}

# Welcome dialog: New session
WEL_DIALOG_TTL = {'eng': 'New lab session',
                  'esp': 'Sesión del laboratorio nueva'}
WEL_DIALOG_MSG = {'eng': 'Lab session name:',
                  'esp': 'Nombre de la sesión'}


#################################
#                               #           
#       Window: SETTINGS        #
#                               #
#################################

SET_WIN_TITLE = {'eng': 'OpenVoltam | Settings',
                'esp': 'OpenVoltam | Ajustes'}
SET_TITLE = {'eng': '<b>Settings</b>',
            'esp': '<b>Ajustes</b>'}
SET_LANG = {'eng': 'Language',
            'esp': 'Idioma'}

            
#################################
#                               #           
#       Window: MAIN            #
#                               #
#################################

# Menu bar: Lab session
MAI_MENU_TOP_SESH = {'eng': 'Lab session',
                     'esp': 'Sesión del lab'}
MAI_MENU_SESH_NEW = {'eng': 'New session',
                    'esp': 'Sesión nueva'}
MAI_MENU_SESH_OPN = {'eng': 'Open session',
                    'esp': 'Abrir sesión'}
MAI_MENU_SESH_SET = {'eng': 'Settings',
                    'esp': 'Ajustes'}
MAI_MENU_SESH_CLO = {'eng': 'Close',
                    'esp': 'Cerrar'}

# Menu bar: Method
MAI_MENU_TOP_METH = {'eng': 'Method',
                     'esp': 'Método'}
MAI_MENU_METH_NEW = {'eng': 'New method',
                    'esp': 'Método nuevo'}
MAI_MENU_METH_OPN = {'eng': 'Open method',
                    'esp': 'Abrir método'}
MAI_MENU_METH_RUN = {'eng': 'Edit run method',
                    'esp': 'Editar método usado'}

# Menu bar: Sample
MAI_MENU_TOP_SAMP = {'eng': 'Sample',
                     'esp': 'Muestra'}
MAI_MENU_SAMP_NEW = {'eng': 'New sample',
                    'esp': 'Muestra nueva'}
MAI_MENU_SAMP_EDI = {'eng': 'Edit sample info',
                    'esp': 'Editar muestra'}
MAI_MENU_SAMP_DEL = {'eng': 'Delete sample',
                    'esp': 'Borrar muestra'}

# Menu bar: Run
MAI_MENU_TOP_RUN = {'eng': 'Run',
                    'esp': 'Medición'}
MAI_MENU_RUN_NEW = {'eng': 'New run',
                    'esp': 'Medición nueva'}
MAI_MENU_RUN_FRO = {'eng': 'New run from config',
                    'esp': 'Medición nueva de anterior'}
MAI_MENU_RUN_RED = {'eng': 'Rerun',
                    'esp': 'Medir de nuevo'}
MAI_MENU_RUN_VIE = {'eng': 'Run info',
                    'esp': 'Detalles de la medición'}
MAI_MENU_RUN_INF = {'eng': 'Method info',
                    'esp': 'Detalles del método'}
MAI_MENU_RUN_NOT = {'eng': 'Edit rep note',
                    'esp': 'Editar nota del rep'}
MAI_MENU_RUN_EXP = {'eng': 'Export',
                    'esp': 'Exportar'}
MAI_MENU_RUN_DEL = {'eng': 'Delete',
                    'esp': 'Borrar'}

# Menu bar: Analysis
MAI_MENU_TOP_ANA = {'eng': 'Analysis',
                     'esp': 'Analizar'}
MAI_MENU_ANA_GRA = {'eng': 'Graph',
                    'esp': 'Visualizar'}
MAI_MENU_ANA_ANA = {'eng': 'Analyze',
                    'esp': 'Analizar'}
MAI_MENU_ANA_CAL = {'eng': 'Calculate',
                    'esp': 'Calcular'}
MAI_MENU_ANA_RES = {'eng': 'Results',
                    'esp': 'Resultados'}
     
# Right-click menu (only options not also available thru menu bar     
MAI_MENU_MOVE_TO = {'eng': 'Move to',
                    'esp': 'Mover a'}
                    
# Main window header buttons
MAI_BUT_SAMP = {'eng': 'New sample',
                'esp': 'Muestra nueva'}
MAI_BUT_RUN = {'eng': 'New run',
                'esp': 'Medición nueva'}                    
MAI_BUT_CALC = {'eng': 'Calculate',
                'esp': 'Calcular'}                    
MAI_BUT_RESU = {'eng': 'Results',
                'esp': 'Resultados'}

# Main window within tab-view: sample info pane
MAI_TAB_DATE = {'eng': 'Date collected',
                'esp': 'Fecha recolectada'}
MAI_TAB_LOCA = {'eng': 'Location',
                'esp': 'Ubicación'}
MAI_TAB_CONT = {'eng': 'Contact',
                'esp': 'Contacto'}
MAI_TAB_CLTR = {'eng': 'By',
                'esp': 'Por'}
MAI_TAB_NOTE = {'eng': 'Note',
                'esp': 'Nota'}
                
# Main window within tab-view: rep column headers
MAI_TAB_COL_REPL = {'eng': 'Replicate',
                    'esp': 'Repetición'}
MAI_TAB_COL_STAT = {'eng': 'Status',
                    'esp': 'Estado'}
MAI_TAB_COL_DATE = {'eng': 'Last run',
                    'esp': 'Última medición'}
MAI_TAB_COL_NOTE = MAI_TAB_NOTE                   
MAI_TAB_COL_ANAL = {'eng': 'Analyzed',
                    'esp': 'Analizado'}
                    
# Main window within tab-view: titles within each run box
MAI_TAB_RUN_HEAD = MAI_MENU_TOP_RUN 
MAI_TAB_RUN_TYPE = {'eng': 'Type',
                    'esp': 'Tipo'}
MAI_TAB_RUN_METH = MAI_MENU_TOP_METH
MAI_TAB_RUN_NOTE = MAI_TAB_NOTE
RUN_TYPES = {
    g.R_TYPE_BLANK: {'eng': 'Blank',
                     'esp': 'Vacio'},
    g.R_TYPE_SAMPLE: {'eng': 'Sample',
                      'esp': 'Muestra'},
    g.R_TYPE_STDADD: {'eng': 'Standard addition',
                      'esp': 'Concentrato agregado'}}

# Main window within tab-view: rep rows
MAI_TAB_REP_HEAD = {'eng': 'Rep.',
                    'esp': 'Rep.'}
                    
MAI_TAB_RUN_ABRV = {'eng': 'Run-',
                    'esp': 'Med-'}
MAI_TAB_REP_ABRV = {'eng': 'Rep-',
                    'esp': 'Rep-'}

MAI_TAB_REP_STAT = {
    g.R_STATUS_PENDING: {'eng': 'Pending',
                         'esp': 'Pendiente'},
    g.R_STATUS_ERROR: {'eng': 'Error',
                       'esp': 'Fallo'},
    g.R_STATUS_COMPLETE: {'eng': 'Complete',
                          'esp': 'Hecho'}}

# Main window popups window: Close
MAI_POP_CLO_TIT = {'eng': 'Are you sure?',
                   'esp': 'Para confirmar...'}
MAI_POP_CLO_MSG = {'eng': 'This will close this sample and all associated windows including active runs, run configurations, and analysis. Unsaved progress will be lost.\n\nAre you sure you want to close?\n',
                   'esp': 'Esto cerrará la muestra y todas sus ventanas relacionadas incluso mediciones activas, configuraciones de mediciones y analisis. El trabajo no guardardo se perderá.\n\nFavor de confirmar.\n'} 
MAI_POP_BUT_CLO = {'eng': 'Close',
                   'esp': 'Cerrar'}
MAI_POP_BUT_CAN = DIALOG_DISC_BUT_CNCL

# Main window popups window: Export result popup
MAI_POP_EXP_TITL = SB_EXPORT_GOOD
MAI_POP_EXP_ERRR = {'eng': 'ERROR MESSAGE',
                    'esp': 'MENSAJE DEL FALLO'}
MAI_POP_EXP_MWRN = {'eng': 'Warning: Failed to export',
                    'esp': 'Aviso: Falló de exportar'}
MAI_POP_EXP_SUCS = {'eng': 'Successfully exported',
                    'esp': 'Exitos'}
MAI_POP_EXP_TWRN = {'eng': 'Warning: some replicates failed to export',
                    'esp': 'Aviso: no logró exportar todas las mediciones'}
MAI_POP_EXP_TERR = {'eng': 'ERROR on export',
                    'esp': 'FALLO en exportar'}
                    
# Main window popup: Replicate note
MAI_POP_RNTE_TTL = {'eng': 'Replicate note | ',
                    'esp': 'Nota sobre la repetición | '}
                    
# Main window popup: None of the selected reps have data to analyze
MAI_POP_ANA_NAN = {'eng': 'None of the selected runs have data, please collect some data and try again.',
                   'esp': 'Ninguna de las repeticiones selecionadas contienen datos. Favor de recolectar datos e intentar de nuevo.'}
                    
# Main window popup: confirm export ALL
MAI_POP_EXPORT_ALL = {'eng': 'This will export the entire lab session to one CSV file. To export individual runs, select them before clicking "export".\n\nWould you like to continue with exporting all?',
                      'esp': 'Esto exportará la sesión completa a un archivo de CSV. Para exportar mediciones individuales, selecciónalas antes de hacer clíc en "exportar".\n\n¿Quiere seguir exportando la sessión completa?'}

# Main window popup: Redo run confirmation
MAI_POP_RERUN = {'eng': 'This modifies a previous run.\nAll data and analysis for this run will be lost.\nAre you sure you want to rerun?\n\n(To create a *new run* with this run\'s configuration,  select "New run from config".)',
                 'esp': 'Esto modificará una medición anterior.\nSe perderán todos los datos y análisis.\nFavor de confirmar.\n\n(Para crear una *medición nueva* con una configuración igual a esta medición, selecciona "Medición nueva de anterior".)'}
MAI_POP_RERUN_YES = {'eng': 'Rerun',
                     'esp': 'Medir de nuevo'}
                     
# Main window popup: Edit lab session name
MAI_POP_EDIT_LSSH_TTL = {'eng': 'Edit lab session name',
                         'esp': 'Editar nombre de la sesión'}
MAI_POP_EDIT_LSSH = {'eng': 'Lab session name:',
                     'esp': 'Nombre de la sesión'}
                     
#################################
#                               #           
#       Window: SAMPLE          #
#                               #
#################################

SAM_TITLE = {
    g.WIN_MODE_NEW: {'eng': 'New sample',
                     'esp': 'Muestra nueva'},
    g.WIN_MODE_EDIT: {'eng': 'Edit sample',
                      'esp': 'Editar muestra'}}
                      
SAM_NAM = {'eng': 'Sample name',
           'esp': 'Nombre de la muestra'}
SAM_DAT = {'eng': 'Date collected',
           'esp': 'Fecha recolectado'}
SAM_LOC = {'eng': 'Location collected',
           'esp': 'Ubicación recolectado'}
SAM_CON = {'eng': 'Contact',
           'esp': 'Contacto'}
SAM_WHO = {'eng': 'Collected by',
           'esp': 'Recolectado por'}
SAM_NOT = {'eng': 'Notes',
           'esp': 'Notas'}
    
# Sample window-specific popup validation messages    
SAM_VALID_MSG = {'eng': 'The name is too short.\nPlease enter a sample name that contains at least three characters.',
                 'esp': 'El nombre es demaciado corto.\nFavor de ingresar un nombre de la muestra que contenga al menos tres carácteres.'}
          
#################################
#                               #           
#       Window: Run Config      #
#                               #
#################################

RCF_TITL_BSE = {'eng': 'Run configuration',
                'esp': 'Configuración de medición'}
RCF_TITL_NEW = {'eng': 'New',
                'esp': 'Nueva'}
RCF_TITL_EDT = {'eng': 'Edit',
                'esp': 'Editar'}
RCF_TITL_VIE = {'eng': 'View',
                'esp': 'Ver'}

RCF_SAMP = {'eng': 'Sample',
            'esp': 'Muestra'}
RCF_METH = {'eng': 'Method',
            'esp': 'Método'}
RCF_LOAD = {'eng': 'Load from file',
            'esp': 'Cargar de archivo'}
RCF_DEVC = {'eng': 'Device',
            'esp': 'Dispositivo'}
RCF_TYPE = {'eng': 'Run type',
            'esp': 'Tipo de medición'}
RCF_REPS = {'eng': 'Repeats',
            'esp': 'Repeticiones'}
RCF_VMTH = {'eng': 'View method details',
            'esp': 'Ver detalles del método'}
RCF_NOTE = SAM_NOT
RCF_VSPL = {'eng': 'Sample volume [mL]',
            'esp': 'Volumen de la muestra [mL]'}
RCF_VTOT = {'eng': 'Total volume [mL]',
            'esp': 'Volumen total [mL]'}
RCF_GSMP = {'eng': 'Sample parameters',
            'esp': 'Parámetros de la muestra'}
RCF_VSTD = {'eng': 'Volume standard added [uL]',
            'esp': 'Volumen de concentrato agregado [uL]'}
RCF_CSTD = {'eng': 'Standard concentration',
            'esp': 'Concentración del concentrato'}
RCF_GSTD = {'eng': 'Standard addition parameters',
            'esp': 'Parámetros del concentrato agregado '}
RCF_BNEW = {'eng': 'Ready to run!',
            'esp': '¡Listo para medir!'}
RCF_BEDT = {'eng': 'Save changes',
            'esp': 'Guardar'}
RCF_BVIE = {'eng': 'Edit configs',
            'esp': 'Editar'}
RCF_SLCT = {'eng': 'Select...',
            'esp': 'Selecionar...'}
RCF_TYPE_OPTS = {
    g.R_TYPE_BLANK: {'eng': 'Blank',
                     'esp': 'Vacia'}, 
    g.R_TYPE_SAMPLE: {'eng': 'Sample',
                     'esp': 'Muestra'}, 
    g.R_TYPE_STDADD: {'eng': 'Standard addition',
                     'esp': 'Concentrato agregado'}}   
                     
RCF_VLD_TITL = {'eng': 'Alert!',
                'esp': '¡Alerta!'}
RCF_VLD_SMPL = {'eng': 'Please select a sample to proceed.',
                'esp': 'Favor de selecionar una muestra.'}
RCF_VLD_METH = {'eng': 'Please select a method to proceed.',
                'esp': 'Favor de seleccionar un método.'}
RCF_VLD_DEVC = {'eng': 'Please select a device to proceed.',
                'esp': 'Favor de seleccionar un dispositivo.'}
RCF_VLD_TYPE = {'eng': 'Please select a run type to proceed.',
                'esp': 'Favor de seleccionar un tipo de medición.'}
RCF_VLD_SAM0 = {'eng': 'Neither the sample nor total volume can be 0. Please check the sample parameters.',
                'esp': 'Ni el volumen de la muestra ni el total pueden ser 0. Favor de revisar los parámetros de la muestra.'}
RCF_VLD_STOT = {'eng': 'The sample volume cannot be larger than the total volume. Please check the sample parameters.',
                'esp': 'El volumen de la muestra no puede ser más grande que el volumen total. Favor de revisar los parámetros de la muestra.'}
RCF_VLD_VCC0 = {'eng': 'You probably added some standard. Please check the standard addition parameters.',
                'esp': 'A lo mejor usted agregó un concentrato. Favor de revisar los parámetros del concentrato agregado.'}
RCF_VLD_CCC0 = {'eng': 'The concentration of the standard is probably not 0. Please check the standard addition parameters.',
                'esp': 'Lo más probable es que la concentración del concentrato no sea 0. Favor de revisar los parámetros del concentrato agregado.'}
RCF_VLD_GPIO = {'eng': 'This device does not have enough input/output pins to control all the external devices in that method.\nPlease try either another device or another method.',
                'esp': 'Este dispositivo no tiene los pins necesarios para controlos todos los dispositivos externos en este método.\nFavor de cambiar el dispositivo o el método.'}
RCF_VLD_IRNG = {'eng': 'The selected device is not compatible with the current range of the selected method.',
                'esp': 'El dispositivo seleccionado no es compatible con el rango del corriente del método seleccionado.'}
RCF_VLD_VMAX = {'eng': 'The max voltages in the method are too large for the selected device.',
                'esp': 'Los voltajes máximos del método son demaciado grandes para el dispositivo seleccionado.'}

#################################
#                               #           
#    Window: Runner/Run View    #
#                               #
#################################

#Window title
RUN_TTL = {'eng': 'Run viewer',
           'esp': 'Medidor'}

#Upper left box
RUN_BGN_BTN = {'eng': 'Begin run',
               'esp': 'Comenzar medición'}
RUN_ERR_2 = {'eng': 'No potentiostat detected. Please ensure that one is connected and try again.',
             'esp': 'No se detecta un potenciostato. Favor de asegurar que uno esté conectado e intentar de nuevo.'}
RUN_ERR_2_BTN = {'eng': 'Try again',
                 'esp': 'Intentar de nuevo'}             
RUN_ERR_3 = {'eng': 'Error during run! Please check potentiostat connection and select an option:',
             'esp': '¡La medición falló! Favor de revisar la conexción con el potenciostato y seleccinar una opción:'}
RUN_ERR_3_BTN1 = {'eng': 'Save data and go to next',
                  'esp': 'Guardar los datos y seguir a la próxima medición'}
RUN_ERR_3_BTN2 = {'eng': 'Go to next rep WITHOUT saving',
                  'esp': 'Seguir a la próxima medición SIN guardar'}
RUN_ERR_3_BTN3 = {'eng': 'Erase data and try again',
                  'esp': 'Borrar los datos e intentar de nuevo'}                 
RUN_ERR_4 = {'eng': 'Yikes, we ran into an error saving the run.',
             'esp': 'Hijoles, el proceso falló en guardar los datos.'}
RUN_ERR_4_BTN1 = RUN_ERR_2_BTN
RUN_ERR_4_BTN2 = {'eng': 'Go to next rep WITHOUT saving',
                  'esp': 'Avanzar a la próxima medición SIN guardar'}
RUN_DONE = {'eng': 'Run complete!',
            'esp': '¡Medición completa!'}
RUN_DONE_BTN1 = {'eng': 'Analyze results',
                 'esp': 'Analizar resultados'}
RUN_DONE_BTN2 = {'eng': 'Close',   
                 'esp': 'Cerrar'}
RUN_ERR_6 = {'eng': 'Error with potentiostat configuration:',
             'esp': 'Hubo un fallo con la configuración del potenciostato:'}
RUN_ERR_6_VMAX = {'eng': "The method's voltage is too extreme for this device!",
                  'esp': "¡El voltaje del método sobrepasa la capacidad de este dispositivo!"} 
RUN_ERR_6_BTN1 = {'eng': 'Continue',
                  'esp': 'Continuar'}
RUN_ERR_6_BTN2 = {'eng': 'Exit without saving',
                  'esp': 'Salir sin guardar'}  
RUN_ERR_7 = {'eng': 'There was an error with the pins that connect to external devices.',
             'esp': 'Hubo un fallo con los pins que conectan con los dispositivos externos.'}
RUN_ERR_7_BTN1 = RUN_ERR_2_BTN
RUN_ERR_7_BTN2 = {'eng': 'Disable external devices and try again',
                  'esp': 'Inabilitar los dispositivos externos e intentar de nuevo'}
RUN_ERR_7_BTN3 = {'eng': 'Save and go to next task',
                  'esp': 'Guardar y seguir a la próxima'}   

#Tab info/gpio box on left
RUN_TAB0 = {'eng': 'Run details',
            'esp': 'Detalles de la medición'}
RUN_TAB1 = {'eng': 'External devices',
            'esp': 'Dispositivos externos'}  
RUN_RUN_ABRV = MAI_TAB_RUN_ABRV
RUN_REP_ABRV = MAI_TAB_REP_ABRV      
RUN_INFO_TYPE = {'eng': 'Run type: ',
                 'esp': 'Tipo de medición: '}
RUN_INFO_METH = {'eng': 'Method: ',
                 'esp': 'Método: '}
RUN_INFO_DVCE = {'eng': 'Device: ',
                 'esp': 'Dispositivo: '}  
RUN_INFO_RCUR = {'eng': 'Current range: ',
                 'esp': 'Rango del corriente: '}      
RUN_INFO_FREQ_1 = {'eng': 'Sample frequency: ',
                   'esp': 'Frecuencia de recolección: '}    
RUN_INFO_FREQ_2 = {'eng': 'Every ',
                   'esp': 'Cada '}    
RUN_INFO_FREQ_3 = {'eng': ' miliseconds',
                   'esp': ' milisegundos'}  
RUN_INFO_NOTE_RUN = {'eng': 'Run note: ',
                     'esp': 'Nota de la medición: '}  
RUN_INFO_NOTE_REP = {'eng': 'Replicate note: ',
                     'esp': 'Nota de la repetición: '}
RUN_INFO_TSKS = {'eng': 'Tasks to run:',
                 'esp': 'Para hacer:'}  
RUN_DONE_TTL = {'eng': 'Run summary',
                'esp': 'Resumen de actividad'}
RUN_DONE_GOOD = SB_GNRL_GOOD
RUN_DONE_ER_1 = {'eng': 'Error',
                 'esp': 'Falló'}
RUN_DONE_ER_2 = {'eng': 'during the replicate (Caution: some data may have been saved.)',
                 'esp': 'durante la repetición (¡Aguas! Es posible que se guardaron datos.)'}                              
RUN_GPIO_TTL = {'eng': 'External device pin mapping:',
                'esp': 'Conexciones para dispositivos externos'}
RUN_GPIO_DEV = {'eng': 'Device: ',
                'esp': 'Dispositivo: '}                
RUN_GPIO_NONE = {'eng': 'This method has no external devices.',
                 'esp': 'No hay dispositivos externos en este método.'}

#Stop button               
RUN_STOP = {'eng': '\nSTOP\n',
            'esp': '\nALTO\n'}
RUN_STOP_TT = {'eng': 'To stop run, just unplug device from computer!',
               'esp': 'Para parar la medición, ¡sólo desconecta el dispositivo de la computadora!'}
RUN_CLOSE = {'eng': 'Sorry, cannot close this window while the run is ongoing. If you need to stop an ongoing run, just unplug the potentiostat!',
             'esp': 'Lo siento, no se puede cerrar esta ventana durante una medición. Para parar una medición, ¡sólo desconecta el potenciostato!'}
             
#Right side of status bar
RUN_STTS_TASK = {'eng': 'Task ',
                 'esp': 'Tarea '}
RUN_STTS_OF = {'eng': ' of ',
               'esp': ' de '}
RUN_GPIO_OFF = {'eng': 'OFF',
                'esp': 'APAGAD@'}
RUN_GPIO_ON = {'eng': 'ON',
               'esp': 'ENCENDID@'}               

# Left side of status bar           
RUN_STTS_RUNNING = {'eng': 'Running...',
                    'esp': 'Midiendo...'}
RUN_STTS_SAVING = {'eng': 'Saving...',
                   'esp': 'Guardando...'}
RUN_STTS_COMPLETE = SB_GNRL_GOOD
RUN_STTS_ERROR = {'eng': 'Error!',
                  'esp': '¡Fallo!'}


#################################
#                               #           
#  Window: Results View (Graph) #
#                               #
#################################

RVW_HEAD = {'eng': 'Results viewer',
            'esp': 'Ver resultados'}
            

#################################
#                               #           
#       Window: Analyze         #
#                               #
#################################

ANA_HEAD = {'eng': 'Analyze',
            'esp': 'Analizar'}
ANA_TITL = {'eng': 'Runs to analyze:',
            'esp': 'Mediciones para analizar:'}
ANA_HELP = {'eng': "Press 'z' on the keyboard to toggle between baseline endpoints.",
            'esp': "Omprimir la 'z' en el teclado para cambiar entre los puntos extremos."}
ANA_RLTS =  {'eng': 'Show results',
             'esp': 'Mostrar resultados'}
ANA_CPLT =  {'eng': 'Complete',
             'esp': 'Hecho'}
       
ANA_RUN_ABRV = MAI_TAB_RUN_ABRV
ANA_REP_ABRV = MAI_TAB_REP_ABRV

ANA_BUT_NEXT = {'eng': 'Accept && next',
                'esp': 'Aceptar y seguir'}
ANA_BUT_SAVE = {'eng': 'Save all',
                'esp': 'Guardar todo'}

ANA_C_TYPES = {
    g.C_TYPE_PEAKBASE: {'eng': 'Peak ht (from base)',
                        'esp': 'Altura (de la base)'}, 
    g.C_TYPE_PEAKZERO: {'eng': 'Peak ht (from 0)',
                        'esp': 'Altura (de 0)'}, 
    g.C_TYPE_SLOPE_L: {'eng': 'Deriv (L)',
                       'esp': 'Deriv (izq.)'}, 
    g.C_TYPE_SLOPE_R: {'eng': 'Deriv (R)',
                       'esp': 'Deriv (der.)'}, 
    g.C_TYPE_SLOPE_AVG: {'eng': 'Deriv (avg)',
                         'esp': 'Deriv (prom.)'}, 
    g.C_TYPE_AREA: {'eng': 'Area',
                    'esp': 'Área'}}
                  

#################################
#                               #           
#       Window: Calculate       #
#                               #
#################################
# Header
CLC_HEAD_RES = {'eng': 'Results',
                'esp': 'Resultados'}
CLC_HEAD_NEW = {'eng': 'New calculation',
                'esp': 'Cálculo nuevo'}
CLC_HEAD_EDT = {'eng': 'Edit calculation',
                'esp': 'Editar cálculo'}
CLC_HEAD_VIE = {'eng': 'View calculation',
                'esp': 'Ver cálculo'}
                
# Right / results pane    
CLC_RGT_TTL = {'eng': 'Results',
               'esp': 'Resultados'}
CLC_RGT_HLP = {'eng': '<i>Double-click a <b>result</b> to view.</i>',
               'esp': '<i>Para ver un <b>resultado</b> hazlo doble-clic.</i>'}
CLC_RGT_ARC = {'eng': '[ARCHIVED]',
               'esp': '[ARCHIVADO]'}
CLC_RGT_NTE = MAI_TAB_NOTE
CLC_RGT_CPY = {'eng': "[COPY of calculation for sample: '",
               'esp': "[COPIA DE calc para la muestra: '"}
CLC_RGT_CPY_END = {'eng': "']",
                   'esp': "']"}
CLC_CALC_PREFIX = {'eng': 'calc-',
                   'esp': 'calc-'}

# Description of actual result (for right pane, embed, and bottom-left results box)
CLC_RES_ERR = {'eng': 'ERROR',
               'esp': 'FALLO'}
CLC_RES_ISF = {'eng': 'INSUFFICIENT DATA',
               'esp': 'DATOS INSUFICIENTES'}
CLC_RES_NDT = {'eng': 'NO DETECT',
               'esp': 'NO DETECTADO'}
CLC_RES_WRN = {'eng': 'WARNING',
               'esp': 'AVISO'}
               
CLC_RES_NEG = {'eng': 'Results are negative, please check the way the calculation is set up',
               'esp': 'El resultado es negativo, favor de revisar el cálculo'}
CLC_RES_VAR = {'eng': 'The data range is quite broad. Try adding additional replicates or standard additions.',
               'esp': 'El rango es ámplio. Para encogerlo, agrega más repeticiones o concentratos agregados.'}
CLC_RES_NDL = {'eng': 'No detection limit set in method...examine the margin of error closely before using.',
               'esp': 'No hay límite de deteción en el método...revisa bien el márgen de error antes de usar los resultados.'}
CLC_RES_ALT = {'eng': 'Archived calculations cannot be edited. To modify this calculation, duplicate it then edit the resulting copy.',
               'esp': 'No se pueden editar los cálculos archivados. Para modificarlo, duplícalo y editar la copia.'}
               
# Left + center pane title
CLC_LFT_TTL = {'eng': 'New calculation',
               'esp': 'Cálculo nuevo'}
CLC_LFT_ARC = CLC_RGT_ARC
               
# Left pane
CLC_LFT_SLT = RCF_SLCT
CLC_LFT_SMP = MAI_MENU_TOP_SAMP
CLC_LFT_TYP = {'eng': 'Calculation type',
               'esp': 'Tipo de cálculo'}
CLC_LFT_TPS = {
    g.C_TYPE_PEAKBASE: {'eng': 'Peak height: Over baseline',
                         'esp': 'Altura: Sobre linea base'},
    g.C_TYPE_PEAKZERO: {'eng': 'Peak height: over 0',
                         'esp': 'Altura: sobre 0'},
    g.C_TYPE_SLOPE_L: {'eng': 'Slope: Max left',
                        'esp': 'Pendiente: Izquierda max.'},
    g.C_TYPE_SLOPE_R: {'eng': 'Slope: Max right',
                        'esp': 'Pendiente: Derecha max.'},
    g.C_TYPE_SLOPE_AVG: {'eng': 'Slope: Mean',
                          'esp': 'Pendiente: Promedia'},
    g.C_TYPE_AREA: {'eng': 'Area enclosed',
                     'esp': 'Área encerrada'}}
CLC_LFT_REG_TYP = {'eng': 'Fit regression to',
                   'esp': 'Usar para el modelo'}
CLC_LFT_REG_TPS = {
    g.C_REG_TYPE_PTS: {'eng': 'All points',
                       'esp': 'Todos los puntos'},
    g.C_REG_TYPE_AVG: {'eng': 'Means only',
                       'esp': 'Solo los promedios'}}   
CLC_LFT_NOT = SAM_NOT
CLC_LFT_GRH = {'eng': 'Graph selected',
               'esp': 'Ver mediciones selecionadas'}                                       

# Results box
CLC_LFT_RES = {'eng': 'Show results',
               'esp': 'Mostrar resultados'}
CLC_RES_NONE = {'eng': 'None',
                'esp': 'Ninguno'}
CLC_RES_TITL = {'eng': 'Result',
                'esp': 'Resultado'}
CLC_RES_MODL = {'eng': 'Model',
                'esp': 'Modelo'}
CLC_RES_R2 = {'eng': 'R^2',
              'esp': 'R^2'}
CLC_RES_STDE = {'eng': 'Std. Error',
                'esp': 'Error estándar'}

# Center pane
CLC_CTR_SMP = MAI_MENU_TOP_SAMP 
CLC_CTR_STA = {'eng': 'Standard addition',
               'esp': 'Concentrato agregado'}
CLC_CTR_RUN = MAI_MENU_TOP_RUN 
CLC_CTR_MTH = MAI_MENU_TOP_METH 
CLC_CTR_NTE = MAI_TAB_NOTE   
CLC_CTR_MSG_SA1 = {'eng': 'Please select at least one <b>sample</b> run.',
                   'esp': 'Favor de seleccionar al menos una medición de <b>muestra</b>.'}
CLC_CTR_MSG_SA2 = {'eng': 'Please select at least one run for <b>standard addition ',
                   'esp': 'Favor de seleccionar al menos una medición para <b>concentrato agregado '} 
CLC_CTR_MSG_SA_END = {'eng': '</b>.',
                      'esp': '</b>.'} 
CLC_CTR_MSG_ERR = {'eng': 'There are no available standard additions with the selected method',
                   'esp': 'No hay mediciones de concentrato agregado con el método seleccionado'}

CLC_ALERT_1a = {'eng': 'Cannot delete the calculation that is currently being edited (',
               'esp': 'No se puede borrar el cálculo que se está editando ('}
CLC_ALERT_1b = {'eng': ').\nPlease make a different selection and try again.',
               'esp': '.\nFavor de seleccionar otro e intentar de nuevo.'}               
CLC_ALERT_2 = {'eng': 'Please complete the analysis and try again.',
               'esp': 'Favor de completar el análisis e intentar de nuevo.'}

CLC_TTIP_GREY_REP = {'eng': 'Analyze to proceed',
                     'esp': 'Favor de analizar'}
                     
CLC_RUN_ABRV = MAI_TAB_RUN_ABRV
CLC_REP_ABRV = MAI_TAB_REP_ABRV


#################################
#                               #           
#    Window: Method builder     #
#                               #
#################################

# Window header
MTH_HEAD_BUILDER = {'eng': 'Method builder',
                    'esp': 'Taller de métodos'}
MTH_HEAD_VIEW = {'eng': 'View method',
                 'esp': 'Ver método'}
MTH_HEAD_MODIFY = {'eng': 'Modify method',
                 'esp': 'Modificar método'}

# Method name field
MTH_NAME = {'eng': 'Method name',
            'esp': 'Nombrar el método'}

# Tab names
MTH_TABS = [{'eng': 'Configuration',
             'esp': 'Configuración'},
            {'eng': 'Analysis',
             'esp': 'Análisis'},
            {'eng': 'Calculation',
             'esp': 'Cálculos'}]


#########################
#   TAB: Configuration  #
#########################

# GROUP: Method parameters
MTH_G_MPARAMS = {'eng': 'Method parameters',
                 'esp': 'Propiedades del método'}
MTH_PARAM_DT_0 = {'eng': 'Sample frequency:',
                  'esp': 'Frecuencia del muestreo:'}
MTH_PARAM_DT_1 = {'eng': 'Hz',
                  'esp': 'Hz'}
MTH_PARAM_CURR_RANGE = {'eng': 'Device current range',
                        'esp': 'Rango de corriente del dispositivo'}

# GROUP: External devices
MTH_G_EXTDEV = RUN_TAB1
MTH_EXTDEV_RELAY_0 = {'eng': 'Relay ',
                      'esp': 'Relé '}
MTH_EXTDEV_RELAY_1 = {'eng': ' controls:',
                      'esp': ' controla:'}
MTH_EXTDEV_ADD = {'eng': 'Add external device',
                  'esp': 'Dispositivo externo nuevo'}
MTH_EXTDEV_PLACEHOLDER = {'eng': 'device ',
                          'esp': 'dispositivo '}
                                                    
# Method plot
MTH_V = {'eng': 'V',        # Abbreviation for voltage
         'esp': 'V'}
MTH_S = {'eng': 's',        # Abbreviation for seconds
         'esp': 's'}
MTH_V_S = {'eng': 'V/s',    #Abbreviation for volts / second           
           'esp': 'V/s'}         
MTH_GRAPH_TTL = {'eng': 'Applied voltage [V] vs. time [s]',
                 'esp': 'Voltaje [V] aplicado vs. tiempo [s]'}
MTH_GRAPH_DATA = {'eng': 'data',
                  'esp': 'señal'}
MTH_GRAPH_BACK = {'eng': 'background',
                  'esp': 'fondo'}

# Hide plot labels
MTH_HIDE_LBLS = {'eng': 'Hide plot labels',
                 'esp': 'Esconder etiquetas del gráfico'}    

# GROUP: Add/edit step
MTH_STEP_ADD_TTL = {'eng': 'Add step',              # Groupbox title, add
                    'esp': 'Etapa nueva'}
MTH_STEP_EDIT_TTL = {'eng': 'Edit step',            # Groupbox title, edit
                     'esp': 'Modificar etapa'}
MTH_STEP_NAME = {'eng': 'Step name',
                 'esp': 'Nombre de la etapa'}
MTH_STEP_COLLECT = {'eng': 'On this step collect:',
                    'esp': 'En esta etapa recolecta:'}
MTH_STEP_COLLECT_TYPES = {
    g.M_DATA_NONE: {'eng': 'None',
                    'esp': 'Nada'},
    g.M_DATA_SIGNAL: {'eng': 'Data',
                      'esp': 'Señal'},
    g.M_DATA_BACKGROUND: {'eng': 'Background',
                          'esp': 'Fondo'}}
MTH_STEP_BTN_ADD = {'eng': 'Add',                   # Apply button, add
                    'esp': 'Agregar'}
MTH_STEP_BTN_EDIT = {'eng': 'Apply edits',          # Apply button, edit
                     'esp': 'Aplicar cambios'}
MTH_STEP_TYPE = {'eng': 'Step type',
                 'esp': 'Tipo de etapa'}
MTH_STEP_TYPES = {
    g.M_CONSTANT: {'eng': 'Voltage: constant',
                    'esp': 'Voltaje: fijo'},
    g.M_RAMP: {'eng': 'Voltage: ramp',
                'esp': 'Voltaje: rampa'}}
MTH_STEP_CONST_V = {'eng': 'Voltage [V]',
                    'esp': 'Voltaje [V]'}
MTH_STEP_CONST_T = {'eng': 'Duration [s]',
                    'esp': 'Duración [s]'}
MTH_STEP_RAMP_V0 = {'eng': 'Start voltage [V]',
                    'esp': 'Voltaje inicial [V]'}
MTH_STEP_RAMP_V1 = {'eng': 'End voltage [V]',
                    'esp': 'Voltaje final [V]'}
MTH_STEP_RAMP_SCANRATE = {'eng': 'Scan rate [V/s]',
                          'esp': 'Tasa de la rampa [V/s]'}
MTH_STEP_RELAY_0 = {'eng': '',
                    'esp': '¿'}
MTH_STEP_RELAY_1 = {'eng': ' on during step?',
                    'esp': ' en marcha durante etapa?'}
               
# GROUP: Display chart
MTH_DISP_CONST = {'eng': 'const: ',
                  'esp': 'fijo: '}
MTH_DISP_RAMP = {'eng': 'ramp: ',
                  'esp': 'rampa: '}    
MTH_DISP_RELAY_OFF = {'eng': ' OFF',          
                      'esp': ' APAGAD@'}
MTH_DISP_RELAY_ON = {'eng': ' ON',
                     'esp': ' EN MARCHA'}
MTH_DISP_DATA_OFF = {'eng': 'Data collection OFF',
                     'esp': 'No se recolecta nada'}
MTH_DISP_SIGNAL= {'eng': 'Collecting SIGNAL',
                  'esp': 'Se recolecta LA SEÑAL'}
MTH_DISP_BACKGROUND = {'eng': 'Collecting BACKGROUND',
                       'esp': 'Se recolecta LA BASE'}                     

# GROUP: Chart buttons (see Tooltip section for rest)
MTH_BTN_ADD = {'eng': 'Add new step',
               'esp': 'Agregar etapa nueva'}
MTH_BTN_EDIT = {'eng': 'Edit step',
                'esp': 'Modificar etapa'}
MTH_BTN_CANCEL = DIALOG_DISC_BUT_CNCL   


#########################
#   TAB: Analysis       #
#########################

# GROUP: Peak location
MTH_ANLY_MIN = {'eng': 'Min',
                'esp': 'Mín'}
MTH_ANLY_MAX = {'eng': 'Max',
                'esp': 'Máx'} 
MTH_GBOX_PEAK = {'eng': 'Expected peak location',
                 'esp': 'Ubicación esperada del máximo'}

# GROUP: Smoothing
MTH_SAVGOL_LEN = {'eng': 'Window length',
                  'esp': 'Longitud del marco'}
MTH_SAVGOL_ORDER = {'eng': 'Order of polynomial fit',
                    'esp': 'Orden de la regresión polinómica'}
MTH_SAVGOL_TTL = {'eng': 'Use Savitzky-Golay smoothing',
                  'esp': 'Alisar con el algoritmo Savitzky-Golay'}

# GROUP: Filtering
MTH_LP_ORDER = {'eng': 'Order',
                'esp': 'Orden'}
MTH_LP_FREQ = {'eng': 'Critical frequency',
               'esp': 'Frecuencia crítica'}
MTH_LP_TTL = {'eng': 'Use Low-pass Butterworth smoothing',   
              'esp': 'Usar un filtro Butterworth de paso bajo'}

#########################
#   TAB: Calculation    #
#########################

MTH_CALC_UNIT = {'eng': 'Unit',
                 'esp': 'Unidad'}
MTH_CALC_CONF = {'eng': 'Confidence level',
                 'esp': 'Nivel de confianza'} 
MTH_CALC_DL_BASE = {'eng': 'Detection limit',
                    'esp': 'Límite de medición'}

#################################
#   Method builder Validation   #
#################################

# Add/edit step validation
MTH_DLG_STEP_ERR_TYP = {'eng': 'Please select a type of run',
                        'esp': 'Favor de seleccionar un tipo de paso'}
MTH_DLG_STEP_ERR_DUR = {'eng': 'Please set a duration longer than 0 for this step',
                        'esp': 'Favor de fijar una duración más que 0.'}
MTH_DLG_STEP_ERR_CONSTRAMP = {'eng': 'The endpoints of this ramp have the same value, if this is what you want, please consider a constant volutage. Otherwise...typo?',
                              'esp': 'Los límites de la rampa tienen el mismo valor, si es lo que quiera, favor de usar un voltaje constante. Sino, revisa los límites.'}
MTH_DLG_STEP_ERR_SCANRATE = {'eng': 'Please set a scan rate greater than 0.',
                             'esp': 'Favor de fijar una tasa de la rampa más que 0.'}

# Whole method validation: Configuration tab
MTH_DLG_CALC_SETTINGS = {'eng': 'Warning: Calculation settings',
                         'esp': '¡Aviso! Ajustes del cálculo'}
MTH_DLG_WARN_DATA_COL = {'eng': ' Warning: Data collection',
                         'esp': '¡Aviso! Recolección de datos'}
MTH_DLG_ERROR_NAME = {'eng': 'Please name this method.',
                      'esp': 'Favor de nombrar el método.'}
MTH_DLG_ERROR_NAME_3CHR = {'eng': 'Method name must contain at least three characters.',
                           'esp': 'El nombre del método debe contener al menos trés carácteres.'}                      
MTH_DLG_ERROR_FREQ = {'eng': 'Please select a sample frequency greater than 0.',
                      'esp': 'Favor de seleccionar una frecuencia positiva.'}                      
MTH_DLG_ERROR_CURR = {'eng': 'Please select a current range.',
                      'esp': 'Favor de seleccionar un rango del corriente.'}
MTH_DLG_ERROR_1STEP = {'eng': 'Please add at least one step to the method.',
                      'esp': 'Favor de agregar al menos un paso al método.'}
MTH_DLG_ERROR_DEVNAME = {'eng': 'Please enter a device name for all external devices/relays.',
                         'esp': 'Favor de nombrar cada dispositivo externo/relé.'}                      
MTH_DLG_ERROR_NO_DATA = {'eng': 'This method will not collect any data.\nAre you sure you want to continue?',
                         'esp': 'Este método no recolectará ningún dato.\n¿Quiere proceder?'}                    
MTH_DLG_ERROR_MULT_DATA = {'eng': 'This method has multiple data collection steps.\nAre you sure you want to continue?',
                           'esp': 'Este método tiene varios pasos que recolectan datos.\n¿Quiere proceder?'}
MTH_DLG_ERROR_MULT_BACk = {'eng': 'This method has multiple background data collection steps.\nAre you sure you want to continue?',
                           'esp': 'Este método tiene varios pasos de recolección del fondo.\n¿Quiere proceder?'}
MTH_DLG_ERROR_DATA_TYPES = {'eng': 'The data and background collection steps are of different types.\nAre you sure you want to continue?',
                      'esp': 'Los pasos de recolección de señal y fondo son de tipos distintos.\n¿Quiere proceder?'}                      
MTH_DLG_ERROR_DATA_VALS = {'eng': 'The data and background collection steps have differnt values.\nAre you sure you want to continue?',
                      'esp': 'Los pasos de recolección de señal y fondo tiene valores diferentes.\n¿Quiere proceder?'}                      

# Whole method validation: Analysis tab
MTH_DLG_ERROR_PEAK_LOC = {'eng': 'Please ensure that a valid range is given for peak location (Analysis tab).',
                          'esp': 'Favor de asegurar que haya ingresado un rango válido para la ubicación del máximo (Análisis).'}                      
MTH_DLG_ERROR_SG_WINDOW1 = {'eng': 'The Savitzky-Golay window must be smaller than ',
                            'esp': 'La ventana de Savitzky-Golay debe ser menos que '}                      
MTH_DLG_ERROR_SG_WINDOW2 = {'eng': ', the total number of data points collected (Analysis tab).',
                            'esp': ', la cantidad total de datos recolectados (Análisis).'} 
MTH_DLG_ERROR_SG_ORDER = {'eng': 'The Savitzky-Golay order must be smaller than the window size (Analysis tab).',
                          'esp': 'La orden de Savitzky-Golay tiene que ser menos que la ventana (Análisis).'}
      
# Whole method validation: Calculation tab    
MTH_DLG_ERROR_DL = {'eng': 'No detection limit has been set (Calculation tab).\nAre you sure you want to continue?',
                    'esp': 'No se ha fijado una límite de medición (Cálculos).\n¿Quiere proceder?'}

#################################
#                               #
#  Embed: Std. Add Fitter Plot  #
#                               #
#################################

STD_ADD_X_LBL = {'eng': 'Concentration of added standard [mg/L]',
                 'esp': 'Concentración del concentrato agregado [mg/L]'}
STD_ADD_Y_LBL = {
    g.C_TYPE_PEAKBASE: {'eng': 'Peak height (from baseline) [uA]',
                        'esp': 'Altura (de la línea base) [uA]'},
    g.C_TYPE_PEAKZERO: {'eng': 'Peak height (from zero) [uA]',
                        'esp': 'Altura (de cero) [uA]'},
    g.C_TYPE_SLOPE_L: {'eng': 'Max |slope| on left side of peak [uA/V]',
                       'esp': '|Pediente| máxima del lado izquierdo [uA/V]'},
    g.C_TYPE_SLOPE_R: {'eng': 'Max |slope| on right side of peak [uA/V]',
                       'esp': '|Pediente| máxima del lado derecho [uA/V]'},
    g.C_TYPE_SLOPE_AVG: {'eng': 'Mean of max |slope| on both sides of peak [uA/V]',
                         'esp': 'Promedio de la |pendiente| máxima de ambos lados [uA/V]'},
    g.C_TYPE_AREA: {'eng': 'Area enclosed by curve and baseline [uA*V]',
                    'esp': 'Área encerrada por la curva y la línea base [uA*V]'}}
STD_ADD_Y_UNK = {'eng': 'Please select a calculation type',
                 'esp': 'Favor de seleccionar un tipo de cálculo'}

#################################
#                               #           
#       Embed: Voltamogram      #
#                               #
#################################

VGM_XLBL = {'eng': 'Voltage [V]',
            'esp': 'Voltaje [V]'}
VGM_YLBL = {'eng': 'Current [uA]',
            'esp': 'Corriente [uA]'}
VGM_RUN_ABRV = MAI_TAB_RUN_ABRV
VGM_REP_ABRV = MAI_TAB_REP_ABRV
VGM_TTL = {'eng': 'Voltam-O-Gram',
           'esp': 'Voltamperograma'}
 
#################################
#                               #           
#       Embed: Live run data    #
#                               #
#################################

LRD_TTL = {'eng': 'Potentiostat data',
           'esp': 'Datos del potenciostato'}
LRD_VOLT = VGM_XLBL
LRD_CURR = VGM_YLBL
LRD_TIME = {'eng': 'Time [s]',
            'esp': 'Tiempo [s]'}
      

#################################
#                               #           
#   Process: EXPORT             #
#                               #
#################################

EX_FILENAME = {'eng': 'ov-export',
               'esp': 'exportado-ov'}
EX_TITLE = {'eng': 'OpenVoltam Export File',
            'esp': 'Archivo exportado de OpenVoltam'}
EX_SESH = WEL_SESH            
EX_S_INFO = {'eng': 'Sample info',
             'esp': 'Sobre la muestra'}
EX_R_INFO = {'eng': 'Run/rep info',
             'esp': 'Sobre la medición y repetición'}     
EX_RUNID = {'eng': 'Run ID',
            'esp': 'No. de medición'}
EX_REPID = {'eng': 'Rep ID',
            'esp': 'No. de repetición'}  
EX_DEV = RCF_DEVC    
EX_TYPE = MAI_TAB_RUN_TYPE
EX_SAMPLE_VSAM = {'eng': 'Sample volume',
                  'esp': 'Volumen de muestra'}
EX_SAMPLE_VTOT = {'eng': 'Total volume',
                  'esp': 'Volumen total'}
EX_STDADD_VSTD = {'eng': 'Volume standard added',
                  'esp': 'Volumen de concentrato agregado'}
EX_STDADD_CSTD = {'eng': 'Standard concentration',
                  'esp': 'Concentración del concentrato'}
EX_R_NOTE = {'eng': 'Run notes',
             'esp': 'Notas sobre la medición'}
EX_A_TITLE = {'eng': 'Rep analysis',
              'esp': 'Análisis de la repetición'}
EX_NOA_1 = {'eng': 'NO',
            'esp': 'NO'}
EX_NOA_2 = {'eng': 'ANALYSIS',
            'esp': 'HAY'}
EX_NOA_3 = {'eng': 'AVAILABLE',
            'esp': 'ANÁLISIS'}            
EX_A_PEAK_X = {'eng': 'Peak x',
               'esp': 'X de la cima'}
EX_A_PEAK_Y = {'eng': 'Peak y',
               'esp': 'Y de la cima'}
EX_A_PT1_X = {'eng': 'Left basepoint x',
              'esp': 'X del límite bajo de la base'}
EX_A_PT1_Y = {'eng': 'Left basepoint y',
              'esp': 'Y del límite bajo de la base'}
EX_A_PT2_X = {'eng': 'Right basepoint x',
              'esp': 'X del límite alto de la base'}
EX_A_PT2_Y = {'eng': 'Right basepoint y',
              'esp': 'Y del límite alto de la base'}
EX_DATA_SIG = {'eng': 'Data: SIGNAL',
               'esp': 'Datos: SEÑAL'}
EX_DATA_BCK = {'eng': 'Data: BACKGROUND',
               'esp': 'Datos: FONDO'}
EX_NOD_1 = EX_NOA_1
EX_NOD_2 = {'eng': 'DATA',
            'esp': 'HAY'}
EX_NOD_3 = {'eng': 'AVAILABLE',
            'esp': 'DATOS'}    
               