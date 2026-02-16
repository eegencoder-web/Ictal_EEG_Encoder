# -*- coding: utf-8 -*-
"""
Created on Wed Nov 16 16:22:19 2022

@author: Rawan
"""

import wx
import sys
import pickle
from operator import itemgetter
import copy


eventCounter=0
montageSection=0
elecEventSection=0
remolist=[]

class MyFrame_timing_selector(wx.Frame):  
    def __init__(self):
        super().__init__(parent=None, title='Time Selector', size=(600 , 300))
        panel = wx.Panel(self)
        my_sizer = wx.BoxSizer(wx.VERTICAL)
        
        i=100
        font1 = wx.Font(14, wx.MODERN, wx.NORMAL, wx.NORMAL, False, u'Consolas')
        #font2 = wx.Font(14, wx.MODERN, wx.NORMAL, wx.NORMAL, False, u'Consolas')
        
        labevnum = '''Please write the START-END time in the form HHMMSS'''
        labeltxtnum = wx.StaticText(panel, label = labevnum)
        labeltxtnum.SetPosition((20, 50))
        
        labevnum = '''Start'''
        labelstart = wx.StaticText(panel, label = labevnum)
        labelstart.SetPosition((50, 110))
        #labelstart.SetFont(font2)
        
        labevnum = '''End'''
        labelend = wx.StaticText(panel, label = labevnum)
        labelend.SetPosition((150, 110))
        #labelend.SetFont(font2)
        
        
        self.h1=self.text_ctrl = wx.TextCtrl(panel,size=(20,25))
        self.h1.SetPosition((20, 130))
        
        labevnum = ''':'''
        labeltwoDots = wx.StaticText(panel, label = labevnum)
        labeltwoDots.SetPosition((40, 130))
        labeltwoDots.SetFont(font1)
        
        self.m1=self.text_ctrl = wx.TextCtrl(panel,size=(20,25))
        self.m1.SetPosition((50, 130))
        
        labevnum = ''':'''
        labeltwoDots2 = wx.StaticText(panel, label = labevnum)
        labeltwoDots2.SetPosition((70, 130))
        labeltwoDots2.SetFont(font1)
        
        self.s1=self.text_ctrl = wx.TextCtrl(panel,size=(20,25))
        self.s1.SetPosition((80, 130))
        
        labevnum = '''-'''
        labeltwoDots2 = wx.StaticText(panel, label = labevnum)
        labeltwoDots2.SetPosition((105, 130))
        labeltwoDots2.SetFont(font1)
        #---------------------------------------------------------------------
        self.h2=self.text_ctrl = wx.TextCtrl(panel,size=(20,25))
        self.h2.SetPosition((20+i, 130))
        
        labevnum = ''':'''
        labeltwoDots3 = wx.StaticText(panel, label = labevnum)
        labeltwoDots3.SetPosition((40+i, 130))
        labeltwoDots3.SetFont(font1)
        
        self.m2=self.text_ctrl = wx.TextCtrl(panel,size=(20,25))
        self.m2.SetPosition((50+i, 130))
        
        labevnum = ''':'''
        labeltwoDots4 = wx.StaticText(panel, label = labevnum)
        labeltwoDots4.SetPosition((70+i, 130))
        labeltwoDots4.SetFont(font1)
        
        self.s2=self.text_ctrl = wx.TextCtrl(panel,size=(20,25))
        self.s2.SetPosition((80+i, 130))
        
        my_btn = wx.Button(panel, label=wx_text,size=(-1,25))
        my_btn.SetPosition((120+i, 130))
        my_btn.Bind(wx.EVT_BUTTON, self.on_press)  
        
#-------------   new ----------------------------
        panel.SetSizer(my_sizer)
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

    def on_press(self, event):
        global hh1
        hh1=self.h1.GetValue()
        global mm1
        mm1=self.m1.GetValue()
        global ss1
        ss1=self.s1.GetValue()
        
        global hh2
        hh2=self.h2.GetValue()
        global mm2
        mm2=self.m2.GetValue()
        global ss2
        ss2=self.s2.GetValue()
        
        #print("sh:"+str(hh1)+" sm:"+str(mm1)+" ss:"+str(ss1))
        #print("sh:"+str(hh2)+" sm:"+str(mm2)+" ss:"+str(ss2))
        self.Close()
        
#----------------------------------------------------------------------------------------------------
def save_variable_indat(ictus_EEG, montageSection, report_EEG, eventList, ictal_episode_code):
    #filename='ictal_episode_EEG_' + ictal_episode_code +'.dat'
    output=open('ictal_episode_EEG_' + ictal_episode_code +'.dat', 'wb')  # Overwrites any existing file with the same name.    
    pickle.dump(ict, output)
    pickle.dump(montageSection, output)
    pickle.dump(eventList, output)
    pickle.dump(ictus_EEG, output)
    pickle.dump(report_EEG, output)
    output.close()
#----------------------------------------------------------------------------------------------------
class MyFrame_write(wx.Frame):  #Class definition for GUI 'Writing GUI' 
    def __init__(self):
        global wx_text
        super().__init__(parent=None, title='Writing GUI',size=(1000, 200))
        panel = wx.Panel(self)        
        my_sizer = wx.BoxSizer(wx.VERTICAL)        
        self.text_ctrl = wx.TextCtrl(panel)
        my_sizer.Add(self.text_ctrl, 0, wx.ALL | wx.EXPAND, 5)        
        my_btn = wx.Button(panel, label=wx_text)
        my_btn.Bind(wx.EVT_BUTTON, self.on_press)
        my_sizer.Add(my_btn, 0, wx.ALL | wx.LEFT, 5)        
        panel.SetSizer(my_sizer)
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

    def on_press(self, event):
        global value
        global software_user_dialogue 
        value = self.text_ctrl.GetValue()
        if not value:                              
            print("User didn't enter anything!")            
        else:                                  
            print('User typed:')            
        self.Close()
#-----------------------------------------------------------------------------------------------
class MyFrame_Welcome(wx.Frame):  #Class definition for GUI 'Writing GUI' interpreter name
    def __init__(self):
        global wx_text
        super().__init__(parent=None, title='Writing GUI',size=(650, 300))
        panel = wx.Panel(self)        
        my_sizer = wx.BoxSizer(wx.VERTICAL)
        
#-------------   new ----------------------------        

        labevnum = '''Hello dear colleague!
                Welcome to EEG Encoder! 
                Please enter your name and after the Submit Button.'''
        labeltxtnum = wx.StaticText(panel, label = labevnum)
        labeltxtnum.SetPosition((20, 50))
        
        self.text_ctrl = wx.TextCtrl(panel)
        self.text_ctrl.SetPosition((20, 130))      
        my_btn = wx.Button(panel, label=wx_text)
        my_btn.SetPosition((140, 130))
        my_btn.Bind(wx.EVT_BUTTON, self.on_press)  
        
#-------------   new ----------------------------
        panel.SetSizer(my_sizer)
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

    def on_press(self, event):
        global value
        global software_user_dialogue 
        value = self.text_ctrl.GetValue()         
        self.Close()

#-----------------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------------
class MyFrame_code(wx.Frame):  #Class definition for GUI 'Writing GUI' ictal episode code
    def __init__(self):
        global wx_text
        super().__init__(parent=None, title='Writing GUI',size=(650, 300))
        panel = wx.Panel(self)        
        my_sizer = wx.BoxSizer(wx.VERTICAL)
        
#-------------   new ----------------------------        

        labevnum = '''Please write the CODE of the ictal episode'''
        labeltxtnum = wx.StaticText(panel, label = labevnum)
        labeltxtnum.SetPosition((20, 50))
        
        self.text_ctrl = wx.TextCtrl(panel)
        self.text_ctrl.SetPosition((20, 130))      
        my_btn = wx.Button(panel, label=wx_text)
        my_btn.SetPosition((140, 130))
        my_btn.Bind(wx.EVT_BUTTON, self.on_press)  
        
#-------------   new ----------------------------
        panel.SetSizer(my_sizer)
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

    def on_press(self, event):
        global value
        global software_user_dialogue 
        value = self.text_ctrl.GetValue()         
        self.Close()

#-----------------------------------------------------------------------------------------------
class MyFrame_electrographic_events(wx.Frame): #Class definition for GUI 'Types of electrographic events'.   
    def __init__(self):
        super().__init__(parent=None, title='Types of electrographic events', size=(600, 500))
        panel = wx.Panel(self)
        
        i=100
        globaleegchange_btn = wx.Button(panel, label='Global EEG state change', pos=(i+20, 200),size=(140,50))
        globaleegchange_btn.Bind(wx.EVT_BUTTON, self.on_globaleegchange)
                
        othereegchange_btn = wx.Button(panel, label='Other EEG change', pos=(i+200, 200),size=(140,50))
        othereegchange_btn.Bind(wx.EVT_BUTTON, self.on_othereegchange)
                
        ecgchange_btn = wx.Button(panel, label='ECG change', pos=(i+20, 300),size=(140,50))
        ecgchange_btn.Bind(wx.EVT_BUTTON, self.on_ecgchange)
        wavesequence_btn = wx.Button(panel, label='Wave sequence', pos=(i+20, 100),size=(140,50))
        wavesequence_btn.Bind(wx.EVT_BUTTON, self.on_wavesequence)
                
        sharptransients_btn = wx.Button(panel, label='Sharp transients', pos=(i+200, 100),size=(140,50))
        sharptransients_btn.Bind(wx.EVT_BUTTON, self.on_sharptransients)
                
        
        artifact_btn = wx.Button(panel, label='Artifact', pos=(i+200, 300),size=(140,50))
        artifact_btn.Bind(wx.EVT_BUTTON, self.on_artifact)
               
        endbtn = wx.Button(panel, label='End Program', pos=(i+340, 400))
        endbtn.Bind(wx.EVT_BUTTON, self.end_loop)
     
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global ev_electrographic
        ev_electrographic=''
        global eventCounter
        eventCounter=eventCounter+1
        
        global endloop
        endloop=1
        
        global elecEvent
        elecEvent=0
        

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def end_loop(self, event):
        global endloop
        endloop=0                
        print ('User selected: \End Program\n')        
        self.Close()
        
    def on_quit(self, event):
        global ev_elgraphevents_0
        ev_elgraphevents_0=1     
        print ('User selected: \nNext step\n')        
        self.Close()
                
    def on_wavesequence(self, event):
        global ev_elgraphevents_1
        ev_elgraphevents_1=1
        global ev_electrographic
        ev_electrographic='Wave sequence'
        global elecEvent
        elecEvent=1                   
        print ('User selected: \nWave sequence\n')        
        self.Close()
               
    def on_sharptransients(self, event):
        global ev_elgraphevents_2
        ev_elgraphevents_2=1
        global ev_electrographic
        global elecEvent
        elecEvent=2
        ev_electrographic='Sharp transients'              
        print ('User selected: \nSharp transients\n')        
        self.Close()
        
    def on_othereegchange(self,event):
        global ev_elgraphevents_3
        ev_elgraphevents_3=1
        global ev_electrographic
        ev_electrographic='Other EEG change'           
        print('User selected: \nOther EEG change\n')        
        self.Close()
                
    def on_globaleegchange(self,event):
        global ev_elgraphevents_4
        ev_elgraphevents_4=1
        global ev_electrographic
        ev_electrographic='Global EEG change'                
        print ('User selected: \nGlobal EEG change\n')        
        self.Close()
                
    def on_ecgchange(self,event):
        global ev_elgraphevents_5
        ev_elgraphevents_5=1
        global ev_electrographic
        ev_electrographic='ECG change'            
        print('User selected: \nECG change\n')        
        self.Close()
                
    def on_artifact(self,event):
        global ev_elgraphevents_6
        ev_elgraphevents_6=1
        global ev_electrographic
        ev_electrographic='Artifact'              
        print('User selected: \nArtifact\n')
        self.Close()
#----------------------------------------------------------------------------------------------
class MyFrame_wave_sequence(wx.Frame): #Class definition for GUI 'Wave sequence'.   
    def __init__(self):
        super().__init__(parent=None, title='Wave sequences', size=(500, 500))
        panel = wx.Panel(self)
            
        i = 50
        infraslow_btn = wx.Button(panel, label='Infra-slow', pos=(i+20, 100),size=(140,50))
        infraslow_btn.Bind(wx.EVT_BUTTON, self.on_infraslow)
                
        delta_btn = wx.Button(panel, label='Delta', pos=(i+200, 100),size=(140,50))
        delta_btn.Bind(wx.EVT_BUTTON, self.on_delta)
                
        theta_btn = wx.Button(panel, label='Theta', pos=(i+200, 200),size=(140,50))
        theta_btn.Bind(wx.EVT_BUTTON, self.on_theta)
                
        alpha_btn = wx.Button(panel, label='Alpha', pos=(i+20, 200),size=(140,50))
        alpha_btn.Bind(wx.EVT_BUTTON, self.on_alpha)
                
        beta_btn = wx.Button(panel, label='Beta', pos=(i+20, 300),size=(140,50))
        beta_btn.Bind(wx.EVT_BUTTON, self.on_beta)
        
        gamma_btn = wx.Button(panel, label='Gamma', pos=(i+200, 300),size=(140,50))
        gamma_btn.Bind(wx.EVT_BUTTON, self.on_gamma)
               
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global wave
        wave = ''

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue               
        print ('User selected: \nNext step\n')        
        self.Close()
                
    def on_infraslow(self, event):
        global ev_wavesequence_1
        ev_wavesequence_1=1
        global wave
        wave='Infra-slow'                     
        print ('User selected: \nInfra-slow\n')        
        self.Close()
               
    def on_delta(self, event):
        global ev_wavesequence_2
        ev_wavesequence_2=1
        global wave
        wave='Delta'             
        print ('User selected: \nDelta\n')        
        self.Close()
                
    def on_theta(self,event):
        global ev_wavesequence_3
        ev_wavesequence_3=1
        global wave
        wave='Theta'                         
        print ('User selected: \nTheta\n')       
        self.Close()
                
    def on_alpha(self,event):
        global ev_wavesequence_4
        ev_wavesequence_4=1
        global wave
        wave='Alpha'              
        print('User selected: \nAlpha\n')       
        self.Close()
                
    def on_beta(self,event):
        global ev_wavesequence_5
        ev_wavesequence_5=1
        global wave
        wave='Beta'                
        print('User selected: \nBeta\n')       
        self.Close()
                
    def on_gamma(self,event):
        global ev_wavesequence_6
        ev_wavesequence_6=1
        global wave
        wave='Gamma'               
        print('User selected: \nGamma\n')     
        self.Close()
#------------------------------------------------------------------------------------------------
class MyFrame_sharp_transients(wx.Frame): #Class definition for GUI 'Sharp Transients'.   
    def __init__(self):
        super().__init__(parent=None, title='Sharp transients', size=(800, 650))
        panel = wx.Panel(self)
            
        i=150
            
        spikes_btn = wx.Button(panel, label='Spikes', pos=(i+5, 100),size=(100,50))
        spikes_btn.Bind(wx.EVT_BUTTON, self.on_spikes)
                
        polyspikes_btn = wx.Button(panel, label='Poly-spikes', pos=(i+120, 100),size=(140,50))
        polyspikes_btn.Bind(wx.EVT_BUTTON, self.on_polyspikes)
                
        polysharpwavecomplex_btn = wx.Button(panel, label='Poly-sharp-wave complexes', pos=(i+275, 100),size=(240,50))
        polysharpwavecomplex_btn.Bind(wx.EVT_BUTTON, self.on_polysharpwavecomplex)
                
        #------------------------------------------------------- finished
        spikewavecomplex_btn = wx.Button(panel, label='Spike-wave complexes', pos=(i+5, 200),size=(155,50))
        spikewavecomplex_btn.Bind(wx.EVT_BUTTON, self.on_spikewavecomplex)
                
        slowspikewave_btn = wx.Button(panel, label='Slow spike-wave',pos=(i+175, 200),size=(130,50))
        slowspikewave_btn.Bind(wx.EVT_BUTTON, self.on_slowspikewave)
        
        threehertz_btn = wx.Button(panel, label='3 Hz spike wave',  pos=(i+315, 200),size=(200,50))
        threehertz_btn.Bind(wx.EVT_BUTTON, self.on_threehertz)
        #----------------------------------------------------- finished
        
        rapidspikewave_btn = wx.Button(panel, label='Rapid spike wave', pos=(i+5, 300),size=(155,50))
        rapidspikewave_btn.Bind(wx.EVT_BUTTON, self.on_rapidspikewave)
                
        irregularspikewave_btn = wx.Button(panel, label='Irregular spike wave', pos=(i+175, 300),size=(130,50))
        irregularspikewave_btn.Bind(wx.EVT_BUTTON, self.on_irregularspikewave)
                
        sharpslowcomplex_btn = wx.Button(panel, label='Sharp-wave-slow-wave complexes',pos=(i+315, 300),size=(200,50))
        sharpslowcomplex_btn.Bind(wx.EVT_BUTTON, self.on_sharpslowcomplex)
        #--------------------------------------------------- finished
        
        
        slowwavespikecomplex_btn = wx.Button(panel, label='Slow-wave-spike complexes', pos=(i+5, 400),size=(160,50))
        slowwavespikecomplex_btn.Bind(wx.EVT_BUTTON, self.on_slowwavespikecomplex)
                
        triphasicwaves_btn = wx.Button(panel, label='Triphasic waves', pos=(i+175, 400),size=(125,50))
        triphasicwaves_btn.Bind(wx.EVT_BUTTON, self.on_triphasicwaves)
                
        periodicdischarges_btn = wx.Button(panel, label='Periodic discharges', pos=(i+315, 400),size=(200,50))
        periodicdischarges_btn.Bind(wx.EVT_BUTTON, self.on_periodicdischarges)
        # ------------------------------------------------------ finished
        burstsuppression_btn = wx.Button(panel, label='Burst suppression', pos=(i+5, 500),size=(160,50))
        burstsuppression_btn.Bind(wx.EVT_BUTTON, self.on_burstsuppression)
                
        hifreqoscillations_btn = wx.Button(panel, label='High frequency oscillations', pos=(i+175, 500),size=(200,50))
        hifreqoscillations_btn.Bind(wx.EVT_BUTTON, self.on_hifreqoscillations)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global sharpVal
        sharpVal = ''

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue        
        print ('User selected: \nNext step\n')        
        self.Close()
                
    def on_spikes(self, event):
        global ev_sharptransients_1
        ev_sharptransients_1=1
        global sharpVal
        sharpVal = 'Spikes'                      
        print ('User selected: \nSpikes\n')       
        self.Close()
               
    def on_polyspikes(self, event):
        global ev_sharptransients_2
        ev_sharptransients_2=1
        global sharpVal
        sharpVal = 'Poly-spikes' 
        print ('User selected: \nPoly-spikes\n')        
        self.Close()
                
    def on_polysharpwavecomplex(self,event):
        global ev_sharptransients_3
        ev_sharptransients_3=1
        global sharpVal
        sharpVal = 'Poly-sharp-wave complexes'                
        print ('User selected: \nPoly-sharp-wave complexes\n')        
        self.Close()
                
    def on_spikewavecomplex(self,event):
        global ev_sharptransients_4
        ev_sharptransients_4=1
        global sharpVal
        sharpVal = 'Spike-wave complexes'             
        print('User selected: \nSpike-wave complexes\n')       
        self.Close()
                
    def on_slowspikewave(self,event):
        global ev_sharptransients_5
        ev_sharptransients_5=1
        global sharpVal
        sharpVal = 'Slow spike-wave'                
        print('User selected: \nSlow spike-wave\n')       
        self.Close()
                
    def on_threehertz(self,event):
        global ev_sharptransients_6
        ev_sharptransients_6=1
        global sharpVal
        sharpVal = '3 Hz spike wave'                
        print('User selected: \n3 Hz spike wave\n')      
        self.Close()
        
    def on_rapidspikewave(self, event):
        global ev_sharptransients_7
        ev_sharptransients_7=1
        global sharpVal
        sharpVal = 'Rapid spike wave'                        
        print ('User selected: \nRapid spike wave\n')        
        self.Close()
               
    def on_irregularspikewave(self, event):
        global ev_sharptransients_8
        ev_sharptransients_8=1
        global sharpVal
        sharpVal = 'Irregular spike wave'               
        print ('User selected: \nIrregular spike wave\n')       
        self.Close()
                
    def on_sharpslowcomplex(self,event):
        global ev_sharptransients_9
        ev_sharptransients_9=1
        global sharpVal
        sharpVal = 'Sharp-wave-slow-wave complexes'                
        print ('User selected: \nSharp-wave-slow-wave complexes\n')       
        self.Close()
                
    def on_slowwavespikecomplex(self,event):
        global ev_sharptransients_10
        ev_sharptransients_10=1
        global sharpVal
        sharpVal = 'Slow-wave-spike complexes'               
        print('User selected: \nSlow-wave-spike complexes\n')       
        self.Close()

    def on_triphasicwaves(self, event):
        global ev_sharptransients_11
        ev_sharptransients_11=1
        global sharpVal
        sharpVal = 'Triphasic waves'                        
        print ('User selected: \nTriphasic waves\n')       
        self.Close()
               
    def on_periodicdischarges(self, event):
        global ev_sharptransients_12
        ev_sharptransients_12=1
        global sharpVal
        sharpVal = 'Periodic discharges'                
        print ('User selected: \nPeriodic discharges\n')        
        self.Close()
                
    def on_burstsuppression(self,event):
        global ev_sharptransients_13
        ev_sharptransients_13=1
        global sharpVal
        sharpVal = 'Burst suppression'               
        print ('User selected: \nBurst suppression\n')        
        self.Close()
                
    def on_hifreqoscillations(self,event):
        global ev_sharptransients_14
        ev_sharptransients_14=1
        global sharpVal
        sharpVal = 'High frequency oscillations'               
        print('User selected: \nHigh frequency oscillations\n')        
        self.Close()
#-----------------------------------------------------------------------------------------------
class MyFrame_global_EEG_state_change(wx.Frame): #Class definition for GUI 'Global EEG state change'.   
    def __init__(self):
        super().__init__(parent=None, title='Global EEG state change', size=(800, 400))
        panel = wx.Panel(self)
        
        i=100
            
        nochange_btn = wx.Button(panel, label='No change', pos=(i+5, 100),size=(100,50))
        nochange_btn.Bind(wx.EVT_BUTTON, self.on_nochange)
                
        decrementalresponse_btn = wx.Button(panel, label='Electro-decremental response', pos=(i+130, 100),size=(180,50))
        decrementalresponse_btn.Bind(wx.EVT_BUTTON, self.on_decrementalresponse)
                
        eegsuppression_btn = wx.Button(panel, label='EEG suppression', pos=(i+320, 100),size=(140,50))
        eegsuppression_btn.Bind(wx.EVT_BUTTON, self.on_eegsuppression)
                
        nobaseline_btn = wx.Button(panel, label='Disappearance of baseline activity', pos=(i+5, 200),size=(190,50))
        nobaseline_btn.Bind(wx.EVT_BUTTON, self.on_nobaseline)
                
        dcpositive_btn = wx.Button(panel, label='DC-shift positive',pos=(i+210, 200),size=(100,50))
        dcpositive_btn.Bind(wx.EVT_BUTTON, self.on_dcpositive)
        
        dcnegative_btn = wx.Button(panel, label='DC-shift negative',pos=(i+320, 200),size=(140,50))
        dcnegative_btn.Bind(wx.EVT_BUTTON, self.on_dcnegative)
               
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global global_eeg_val
        global_eeg_val = ''

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue                
        print ('User selected: \nNext step\n')       
        self.Close()
                
    def on_nochange(self, event):
        global ev_globaleegchange_1
        ev_globaleegchange_1=1
        global global_eeg_val
        global_eeg_val = 'No change'                        
        print ('User selected: \nNo change\n')        
        self.Close()
               
    def on_decrementalresponse(self, event):
        global ev_globaleegchange_2
        ev_globaleegchange_2=1
        global global_eeg_val
        global_eeg_val = 'Electro-decremental response'                
        print ('User selected: \nElectro-decremental response\n')        
        self.Close()
                
    def on_eegsuppression(self,event):
        global ev_globaleegchange_3
        ev_globaleegchange_3=1
        global global_eeg_val
        global_eeg_val = 'EEG suppression'        
        print ('User selected: \nEEG suppression\n')
        self.Close()
                
    def on_nobaseline(self,event):
        global ev_globaleegchange_4
        ev_globaleegchange_4=1
        global global_eeg_val
        global_eeg_val = 'Disappearance of baseline activity'
        print('User selected: \nDisappearance of baseline activity\n')
        self.Close()
                
    def on_dcpositive(self,event):
        global ev_globaleegchange_5
        ev_globaleegchange_5=1
        global global_eeg_val
        global_eeg_val = 'DC-shift positive'
        print('User selected: \nDC-shift positive\n')
        self.Close()
                
    def on_dcnegative(self,event):
        global ev_globaleegchange_6
        ev_globaleegchange_6=1
        global global_eeg_val
        global_eeg_val = 'DC-shift negative'        
        print('User selected: \nDC-shift negative\n')
        self.Close()
#----------------------------------------------------------------------------------------------
class MyFrame_other_EEG_changes(wx.Frame): #Class definition for GUI 'Other EEG changes'.   
    def __init__(self):
        super().__init__(parent=None, title='Other EEG changes', size=(1000, 800))
        panel = wx.Panel(self)
        
        i=100
        slowwavetransients_btn = wx.Button(panel, label='Slow wave transients', pos=(i+5, 100),size=(150,50))
        slowwavetransients_btn.Bind(wx.EVT_BUTTON, self.on_slowwavetransients)
                
        pseudonormalization_btn = wx.Button(panel, label='Pseudo-normalization', pos=(i+180, 100),size=(150,50))
        pseudonormalization_btn.Bind(wx.EVT_BUTTON, self.on_pseudonormalization)
        
     
        lab = "Other: "
        labeltxt = wx.StaticText(panel, label = lab)
        self.othereeg_txt = wx.TextCtrl(panel,size = (150,20))
        self.othereeg_txt.SetPosition((i+40, 200))
        labeltxt.SetPosition((i+5, 200))
        other_btn = wx.Button(panel, label='Submit Other', pos=(i+200, 190),size = (130,30))
        other_btn.Bind(wx.EVT_BUTTON, self.on_othereeg)

        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global other_EEG_val
        other_EEG_val = ''

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue                
        print ('User selected: \nNext step\n')        
        self.Close()
                
    def on_slowwavetransients(self, event):
        global ev_othereegchange_1
        ev_othereegchange_1=1
        global other_EEG_val
        other_EEG_val = 'Slow wave transients'                        
        print ('User selected: \nSlow wave transients\n')       
        self.Close()
               
    def on_pseudonormalization(self, event):
        global ev_othereegchange_2
        ev_othereegchange_2=1
        global other_EEG_val
        other_EEG_val = 'Pseudo-normalization'               
        print ('User selected: \nPseudo-normalization\n')       
        self.Close()
                
    def on_othereeg(self,event):
        global ev_othereegchange_3
        ev_othereegchange_3=1
        global other_EEG_val
        other_EEG_val = self.othereeg_txt.Value
        print ('User selected: \n'+ self.othereeg_txt.Value +'\n')
        self.Close()
#----------------------------------------------------------------------------------------------
class MyFrame_ECG_changes(wx.Frame): #Class definition for GUI 'ECG changes'.   
    def __init__(self):
        super().__init__(parent=None, title='ECG changes', size=(800, 500))
        panel = wx.Panel(self)
        i=100
            
        tachycardia_btn = wx.Button(panel, label='Tachycardia', pos=(i+5, 100),size=(130,50))
        tachycardia_btn.Bind(wx.EVT_BUTTON, self.on_tachycardia)
                
        bradycardia_btn = wx.Button(panel, label='Bradycardia', pos=(i+150, 100),size=(150,50))
        bradycardia_btn.Bind(wx.EVT_BUTTON, self.on_bradycardia)
                
        asystole_btn = wx.Button(panel, label='Asystole',  pos=(i+320, 100),size=(140,50))
        asystole_btn.Bind(wx.EVT_BUTTON, self.on_asystole)
                
        extrasystole_btn = wx.Button(panel, label='Extrasystole', pos=(i+5, 200),size=(130,50))
        extrasystole_btn.Bind(wx.EVT_BUTTON, self.on_extrasystole)
                
        rhythmirregularity_btn = wx.Button(panel, label='Rhythm irregularity', pos=(i+150, 200),size=(150,50))
        rhythmirregularity_btn.Bind(wx.EVT_BUTTON, self.on_rhythmirregularity)
        
        prchange_btn = wx.Button(panel, label='PR change', pos=(i+320, 200),size=(140,50))
        prchange_btn.Bind(wx.EVT_BUTTON, self.on_prchange)
        
        qrschange_btn = wx.Button(panel, label='QRS change', pos=(i+5, 300),size=(130,50))
        qrschange_btn.Bind(wx.EVT_BUTTON, self.on_qrschange)
                
        sttchanges_btn = wx.Button(panel, label='ST-T changes', pos=(i+150, 300),size=(150,50))
        sttchanges_btn.Bind(wx.EVT_BUTTON, self.on_sttchanges)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global ec_ChangeVal
        ec_ChangeVal = ''

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue                
        print ('User selected: \nNext step\n')        
        self.Close()
                
    def on_tachycardia(self, event):
        global ev_ecgchange_1
        ev_ecgchange_1=1
        global ec_ChangeVal
        ec_ChangeVal = 'Tachycardia'                
        print ('User selected: \nTachycardia\n')        
        self.Close()
               
    def on_bradycardia(self, event):
        global ev_ecgchange_2
        ev_ecgchange_2=1
        global ec_ChangeVal
        ec_ChangeVal = 'Bradycardia'         
        print ('User selected: \nBradycardia\n')        
        self.Close()
                
    def on_asystole(self,event):
        global ev_ecgchange_3
        ev_ecgchange_3=1
        global ec_ChangeVal
        ec_ChangeVal = 'Asystole'
        print ('User selected: \nAsystole\n')
        self.Close()
                
    def on_extrasystole(self,event):
        global ev_ecgchange_4
        ev_ecgchange_4=1
        global ec_ChangeVal
        ec_ChangeVal = 'Extrasystole'
        print('User selected: \nExtrasystole\n')
        self.Close()
                
    def on_rhythmirregularity(self,event):
        global ev_ecgchange_5
        ev_ecgchange_5=1
        global ec_ChangeVal
        ec_ChangeVal = 'Rhythm irregularity'        
        print('User selected: \nRhythm irregularity\n')
        self.Close()
                
    def on_prchange(self,event):
        global ev_ecgchange_6
        ev_ecgchange_6=1
        global ec_ChangeVal
        ec_ChangeVal = 'PR change'        
        print('User selected: \nPR change\n')
        self.Close()
        
    def on_qrschange(self, event):
        global ev_ecgchange_7
        ev_ecgchange_7=1
        global ec_ChangeVal
        ec_ChangeVal = 'QRS change'                
        print ('User selected: \nQRS change\n')
        self.Close()
               
    def on_sttchanges(self, event):
        global ev_ecgchange_8
        ev_ecgchange_8=1
        global ec_ChangeVal
        ec_ChangeVal = 'ST-T changes'
        print ('User selected: \nST-T changes\n')
        self.Close()
#----------------------------------------------------------------------------------------------
class MyFrame_artifacts(wx.Frame): #Class definition for GUI 'Artifacts'.   
    def __init__(self):
        super().__init__(parent=None, title='Artifacts', size=(1000, 800))
        panel = wx.Panel(self)
        
        i=100
        muscleartifact_btn = wx.Button(panel, label='Muscle artifact', pos=(i+5, 100),size=(130,50))
        muscleartifact_btn.Bind(wx.EVT_BUTTON, self.on_muscleartifact)
                
        chewingartifact_btn = wx.Button(panel, label='Chewing / sucking artifact', pos=(i+150, 100),size=(150,50))
        chewingartifact_btn.Bind(wx.EVT_BUTTON, self.on_chewingartifact)
                
        blinkingartifact_btn = wx.Button(panel, label='Blinking artifact', pos=(i+320, 100),size=(140,50))
        blinkingartifact_btn.Bind(wx.EVT_BUTTON, self.on_blinkingartifact)
                
        eyemotionartifact_btn = wx.Button(panel, label='Non-blinking eye motion artifact', pos=(i+5, 200),size=(190,50))
        eyemotionartifact_btn.Bind(wx.EVT_BUTTON, self.on_eyemotionartifact)
                
        movementartifact_btn = wx.Button(panel, label='Movement artifact', pos=(i+210, 200),size=(120,50))
        movementartifact_btn.Bind(wx.EVT_BUTTON, self.on_movementartifact)
        
        popelectrodeartifact_btn = wx.Button(panel, label='Pop electrode artifact', pos=(i+340, 200),size=(130,50))
        popelectrodeartifact_btn.Bind(wx.EVT_BUTTON, self.on_popelectrodeartifact)
        
        pulseartifact_btn = wx.Button(panel, label='ECG / pulse artifact', pos=(i+5, 300),size=(120,50))
        pulseartifact_btn.Bind(wx.EVT_BUTTON, self.on_pulseartifact)
                
        pattingartifact_btn = wx.Button(panel, label='Rocking / patting artifact', pos=(i+140, 300),size=(160,50))
        pattingartifact_btn.Bind(wx.EVT_BUTTON, self.on_pattingartifact)

        disconartifact_btn = wx.Button(panel, label='Electrode disconnection artifact', pos=(i+310, 300),size=(190,50))
        disconartifact_btn.Bind(wx.EVT_BUTTON, self.on_disconartifact)                
        
        
        lab = "Other: "
        labeltxt = wx.StaticText(panel, label = lab)
        self.otherartifact = wx.TextCtrl(panel,size = (150,20))
        self.otherartifact.SetPosition((i+40, 400))
        labeltxt.SetPosition((i+5, 405))
        other_btn = wx.Button(panel, label='Submit Other', pos=(i+200, 400))
        other_btn.Bind(wx.EVT_BUTTON, self.on_otherartifact)    
        
        
        #otherartifact_btn = wx.Button(panel, label='Other artifact', pos=(400, 400))
        #otherartifact_btn.Bind(wx.EVT_BUTTON, self.on_otherartifact)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global artifacts_val
        artifacts_val = ''

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue                
        print ('User selected: \nNext step\n')       
        self.Close()
                
    def on_muscleartifact(self, event):
        global ev_artifact_1
        ev_artifact_1=1
        global artifacts_val
        artifacts_val = 'Muscle artifact'               
        print ('User selected: \nMuscle artifact\n')        
        self.Close()
               
    def on_chewingartifact(self, event):
        global ev_artifact_2
        ev_artifact_2=1
        global artifacts_val
        artifacts_val = 'Chewing / sucking artifact'        
        print ('User selected: \nChewing / sucking artifact\n')
        self.Close()
                
    def on_blinkingartifact(self,event):
        global ev_artifact_3
        ev_artifact_3=1
        global artifacts_val
        artifacts_val = 'Blinking artifact'        
        print ('User selected: \nBlinking artifact\n')
        self.Close()
                
    def on_eyemotionartifact(self,event):
        global ev_artifact_4
        ev_artifact_4=1
        global artifacts_val
        artifacts_val = 'Non-blinking eye motion artifact'
        print('User selected: \nNon-blinking eye motion artifact\n')
        self.Close()
                
    def on_movementartifact(self,event):
        global ev_artifact_5
        ev_artifact_5=1
        global artifacts_val
        artifacts_val = 'Movement artifact'        
        print('User selected: \nMovement artifact\n')
        self.Close()
                
    def on_popelectrodeartifact(self,event):
        global ev_artifact_6
        ev_artifact_6=1
        global artifacts_val
        artifacts_val = 'Pop electrode artifact'
        print('User selected: \nPop electrode artifact\n')
        self.Close()
        
    def on_pulseartifact(self, event):
        global ev_artifact_7
        ev_artifact_7=1
        global artifacts_val
        artifacts_val = 'ECG / pulse artifact'                
        print ('User selected: \nECG / pulse artifact\n')
        self.Close()
               
    def on_pattingartifact(self, event):
        global ev_artifact_8
        ev_artifact_8=1
        global artifacts_val
        artifacts_val = 'Rocking / patting artifact'
        print ('User selected: \nRocking / patting artifact\n')
        self.Close()

    def on_disconartifact(self, event):
        global ev_artifact_9
        ev_artifact_9=1
        global artifacts_val
        artifacts_val = 'Electrode disconnection artifact'
        print ('User selected: \nElectrode disconnection artifact\n')
        self.Close()
                
    def on_otherartifact(self, event):
        global ev_artifact_10
        ev_artifact_10=1
        global artifacts_val
        artifacts_val = self.otherartifact.Value
        print ('User selected: \nOther artifact\n')
        self.Close()
#----------------------------------------------------------------------------------------------
class MyFrame_vigilance(wx.Frame): #Class definition for GUI 'Vigilance state of seizure beginning'.   
    def __init__(self):
        super().__init__(parent=None, title='Vigilance state of seizure beginning', size=(700, 500))
        panel = wx.Panel(self)
            
        i=100
        
        wakefulness_btn = wx.Button(panel, label='Wakefulness', pos=(i+20, 100),size=(75,50))
        wakefulness_btn.Bind(wx.EVT_BUTTON, self.on_wakefulness)
 
        stageone_btn = wx.Button(panel, label='Stage 1 of sleep', pos=(i+110, 100),size=(95,50))
        stageone_btn.Bind(wx.EVT_BUTTON, self.on_stageone)
   
        stagetwo_btn = wx.Button(panel, label='Stage 2 of sleep', pos=(i+110, 200),size=(95,50))
        stagetwo_btn.Bind(wx.EVT_BUTTON, self.on_stagetwo)
                
        stagethree_btn = wx.Button(panel, label='Arousal', pos=(i+20, 200),size=(75,50))
        stagethree_btn.Bind(wx.EVT_BUTTON, self.on_arousal)
 
        remsleep_btn = wx.Button(panel, label='REM-sleep', pos=(i+20, 300),size=(75,50))
        remsleep_btn.Bind(wx.EVT_BUTTON, self.on_remsleep)
   
        arousal_btn = wx.Button(panel, label='Stage 3 of sleep', pos=(i+110, 300),size=(95,50))
        arousal_btn.Bind(wx.EVT_BUTTON, self.on_stagethree)
   
        quietsleep_btn = wx.Button(panel, label='Quiet sleep (neonates)', pos=(i+220, 100),size=(180,50))
        quietsleep_btn.Bind(wx.EVT_BUTTON, self.on_quietsleep)
   
        activesleep_btn = wx.Button(panel, label='Active sleep (neonates)', pos=(i+220, 200),size=(180,50))
        activesleep_btn.Bind(wx.EVT_BUTTON, self.on_activesleep)
                          
        indeterminatesleep_btn = wx.Button(panel, label='Indeterminate sleep (neonates)', pos=(i+220, 300),size=(180,50))
        indeterminatesleep_btn.Bind(wx.EVT_BUTTON, self.on_indeterminatesleep)

        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global ev_vigilance
        ev_vigilance=''
        

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global ev_vigilance_0
        ev_vigilance_0=1                
        print ('User selected: \nNext step\n')        
        self.Close()
        
                
    def on_wakefulness(self, event):
        global ev_vigilance_1
        ev_vigilance_1=1
        global ev_vigilance
        ev_vigilance='Wakefulness'
        print ('User selected: \nWakefulness\n')        
        self.Close()
               
    def on_stageone(self, event):
        global ev_vigilance_2
        ev_vigilance_2=1
        global ev_vigilance
        ev_vigilance='Stage 1 of sleep'
        print ('User selected: \nStage 1 of sleep\n')        
        self.Close()
                
    def on_stagetwo(self,event):
        global ev_vigilance_3
        ev_vigilance_3=1
        global ev_vigilance
        ev_vigilance='Stage 2 of sleep'
        print ('User selected: \nStage 2 of sleep\n')
        self.Close()
                
    def on_stagethree(self,event):
        global ev_vigilance_4
        ev_vigilance_4=1
        global ev_vigilance
        ev_vigilance='Stage 3 of sleep'
        print('User selected: \nStage 3 of sleep\n')        
        self.Close()
                
    def on_remsleep(self,event):
        global ev_vigilance_5
        ev_vigilance_5=1
        global ev_vigilance
        ev_vigilance='REM-sleep'             
        print('User selected: \nREM-sleep\n')        
        self.Close()
                
    def on_arousal(self,event):
        global ev_vigilance_6
        ev_vigilance_6=1
        global ev_vigilance
        ev_vigilance='Arousal'
        print('User selected: \nArousal\n')
        self.Close()
        
    def on_quietsleep(self, event):
        global ev_vigilance_7
        ev_vigilance_7=1
        global ev_vigilance
        ev_vigilance='Quiet sleep (neonates)'              
        print ('User selected: \nQuiet sleep (neonates)\n')       
        self.Close()
               
    def on_activesleep(self, event):
        global ev_vigilance_8
        ev_vigilance_8=1
        global ev_vigilance
        ev_vigilance='Active sleep (neonates)'
        print ('User selected: \nActive sleep (neonates)\n')        
        self.Close()
                
    def on_indeterminatesleep(self, event):
        global ev_vigilance_9
        ev_vigilance_9=1
        global ev_vigilance
        ev_vigilance='Indeterminate sleep (neonates)'
        print ('User selected: \nIndeterminate sleep (neonates)\n')        
        self.Close()
#----------------------------------------------------------------------------------------------
class MyFrame_rhythmicity(wx.Frame): #Class definition for GUI 'Rhythmicity'.   
    def __init__(self):
        super().__init__(parent=None, title='Rhythmicity', size=(650, 250))
        panel = wx.Panel(self)
            
        i=50
        
        rhythmic_btn = wx.Button(panel, label='Rhythmic', pos=(i+20, 100),size=(140,50))
        rhythmic_btn.Bind(wx.EVT_BUTTON, self.on_rhythmic)
                
        semirhythmic_btn = wx.Button(panel, label='Semi-Rhythmic', pos=(i+200, 100),size=(140,50))
        semirhythmic_btn.Bind(wx.EVT_BUTTON, self.on_semirhythmic)
                
        irregular_btn = wx.Button(panel, label='Irregular', pos=(i+380, 100),size=(140,50))
        irregular_btn.Bind(wx.EVT_BUTTON, self.on_irregular)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global rythm
        rythm = ''

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue        
        print ('User selected: \nNext step\n')
        self.Close()
                
    def on_rhythmic(self, event):
        global ev_rhythmicity_1
        ev_rhythmicity_1=1
        global rythm
        rythm = 'Rhythmic'              
        print ('User selected: \nRhythmic\n')
        self.Close()
               
    def on_semirhythmic(self, event):
        global ev_rhythmicity_2
        ev_rhythmicity_2=1
        global rythm
        rythm = 'Semi-Rhythmic'               
        print ('User selected: \nSemi-Rhythmic\n')
        self.Close()
                
    def on_irregular(self,event):
        global ev_rhythmicity_3
        ev_rhythmicity_3=1
        global rythm
        rythm = 'Irregular'
        print ('User selected: \nIrregular\n')        
        self.Close()
#----------------------------------------------------------------------------------------------
class MyFrame_dynamics(wx.Frame): #Class definition for GUI 'Dynamics'.   
    def __init__(self):
        super().__init__(parent=None, title='Dynamics', size=(600, 300))
        i = 75
        panel = wx.Panel(self)
        self.cb1 = wx.CheckBox(panel, label = 'Stable',pos = (i+10,i+10))
        self.cb2 = wx.CheckBox(panel, label = 'Spatial Build Up',pos = (i+10,i+40))
        self.cb3 = wx.CheckBox(panel, label = 'Frequency Build Up',pos = (i+10,i+70))
        self.cb4 = wx.CheckBox(panel, label = 'Amplitude Build Up',pos = (i+160,i+10))
        self.cb5 = wx.CheckBox(panel, label = 'Waning Dynamics',pos = (i+160,i+40))
        self.cb6 = wx.CheckBox(panel, label = 'Fluctuate Dynamics',pos = (i+160,i+70))
        
        submit_btn = wx.Button(panel, label='Submit', pos=(i+200, i+120))
        submit_btn.Bind(wx.EVT_BUTTON, self.on_submit)
        
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        font = wx.Font(20, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        
        global dynamicList
        dynamicList=[]
                        
                                
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
  		
        self.Bind(wx.EVT_CHECKBOX,self.onChecked) 
        self.Centre()
        self.Show(True)
        
    def onChecked(self,event):
        cb = event.GetEventObject()
        print(cb.GetLabel(),' is clicked',cb.GetValue())
        if cb.GetValue() == True:
            dynamicList.append(cb.GetLabel())
        if cb.GetValue() == False:
            if cb.GetLabel() in dynamicList:
                dynamicList.remove(cb.GetLabel())
        #print(dynamicList)
        
    def on_submit(self,event):
        self.Close()
        
    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
#----------------------------------------------------------------------------------------------
class MyFrame_exit(wx.Frame): #Class definition for GUI 'EEG Encoder exit'.    
    def __init__(self):
        super().__init__(parent=None, title='EEG Encoder exit', size=(800, 400))
        panel = wx.Panel(self)
    
        script_exit = wx.Button(panel, label='Exit from EEG Encoder', pos=(300, 280))
        script_exit.Bind(wx.EVT_BUTTON, self.on_script_exit)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_script_exit(self, event):
        global ev_exit
        ev_exit=1                        
        print ('User selected: \nExit\n')        
        self.Close()     

#----------------------------------------------------------------------------------------------
class MyFrame_editoverwrite(wx.Frame): #Class definition for GUI 'Edit or Overwrite'.   
    def __init__(self):
        super().__init__(parent=None, title='Edit or Overwrite', size=(500, 300))
        panel = wx.Panel(self)
            

        overwritefile_btn = wx.Button(panel, label='Overwrite', pos=(120, 100),size=(100, 100))
        overwritefile_btn.Bind(wx.EVT_BUTTON, self.on_overwritefile)
 
        editfile_btn = wx.Button(panel, label='Edit', pos=(280, 100),size=(100, 100))
        editfile_btn.Bind(wx.EVT_BUTTON, self.on_editfile)
   
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        
        global ev_vigilance
        ev_vigilance=''
        

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global ev_editoverwrite_0
        ev_editoverwrite_0=1                
        print ('User selected: \nNext step\n')        
        self.Close()
        
                
    def on_overwritefile(self, event):
        global ev_editoverwrite_1
        ev_editoverwrite_1=1
        global ev_editoverwrite
        ev_editoverwrite='Overwrite'
        print ('User selected: \nOverwrite\n')        
        self.Close()
               
    def on_editfile(self, event):
        global ev_editoverwrite_2
        ev_editoverwrite_2=1
        global ev_editoverwrite
        ev_editoverwrite='Edit'
        print ('User selected: \nEdit\n')        
        self.Close()
                     
#----------------------------------------------------------------------------------------------
class MyFrame_montage(wx.Frame): #Class definition for GUI 'Montage'.   
    def __init__(self):
        super().__init__(parent=None, title='Montage', size=(500, 300))
        panel = wx.Panel(self)
            
        banana_btn = wx.Button(panel, label='Double Banana', pos=(5, 100),size = (100,100))
        banana_btn.Bind(wx.EVT_BUTTON, self.on_banana)
                
        transbi_btn = wx.Button(panel, label='Transverse Bipolar', pos=(180, 100),size = (100,100))
        transbi_btn.Bind(wx.EVT_BUTTON, self.on_transbi)
                
        referential_btn = wx.Button(panel, label='Referential', pos=(350, 100),size = (100,100))
        referential_btn.Bind(wx.EVT_BUTTON, self.on_referential)
     
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        global ev_montage
        ev_montage=''
        global montageSection
        montageSection=0
        

        
        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
                        
                                
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.
        
    def on_quit(self, event):
        global software_user_dialogue        
        print ('User selected: \nNext step\n')
        self.Close()
                
    def on_banana(self, event):
        global ev_montage_1
        global ev_montage
        ev_montage='Double Banana'
        global montageSection
        montageSection=1
        ev_montage_1=1                

        print ('User selected: \nBipolar Longitudinal/Double Banana\n')
        self.Close()
               
    def on_transbi(self, event):
        global ev_montage_2
        global ev_montage
        ev_montage='Transverse Bipolar'
        global montageSection
        montageSection=2
        ev_montage_2=1         
        print ('User selected: \nTransverse Bipolar\n')
        self.Close()
                
    def on_referential(self,event):
        global ev_montage_3
        global ev_montage
        ev_montage='Referential'
        global montageSection
        montageSection=3
        ev_montage_3=1
        print ('User selected: \nReferential\n')        
        self.Close()
#----------------------------------------------------------------------------------------------

class MyFrame_banana_a(wx.Frame): #Class definition for GUI 'Channels Banana 1'.   
    def __init__(self):
        super().__init__(parent=None, title='Channels in Double Banana Montage', size=(600, 300))
        i = 50
        panel = wx.Panel(self)
        self.cb1 = wx.CheckBox(panel, label = 'FP1-F3',pos = (i+10,i+10))
        self.cb2 = wx.CheckBox(panel, label = 'F3-C3',pos = (i+10,i+40))
        self.cb3 = wx.CheckBox(panel, label = 'C3-P3',pos = (i+10,i+70))
        self.cb4 = wx.CheckBox(panel, label = 'P3-O1',pos = (i+10,i+100))
        self.cb5 = wx.CheckBox(panel, label = 'FP2-F4',pos = (i+100,i+10))
        self.cb6 = wx.CheckBox(panel, label = 'F4-C4',pos = (i+100,i+40))
        self.cb7 = wx.CheckBox(panel, label = 'C4-P4',pos = (i+100,i+70))
        self.cb8 = wx.CheckBox(panel, label = 'P4-O2',pos = (i+100,i+100))
        self.cb9 = wx.CheckBox(panel, label = 'FP1-F7',pos = (i+200,i+10))
        self.cb10 = wx.CheckBox(panel, label = 'F7-T3',pos = (i+200,i+40))
        self.cb11 = wx.CheckBox(panel, label = 'T3-T5',pos = (i+200,i+70))
        self.cb12 = wx.CheckBox(panel, label = 'T5-O1',pos = (i+200,i+100))
        self.cb13 = wx.CheckBox(panel, label = 'FP2-F8',pos = (i+300,i+10))
        self.cb14 = wx.CheckBox(panel, label = 'F8-T4',pos = (i+300,i+40))
        self.cb15 = wx.CheckBox(panel, label = 'T4-T6',pos = (i+300,i+70))
        self.cb16 = wx.CheckBox(panel, label = 'T6-O2',pos = (i+300,i+100))
        self.cb17 = wx.CheckBox(panel, label = 'FZ-CZ',pos = (i+400,i+10))
        self.cb18 = wx.CheckBox(panel, label = 'CZ-PZ',pos = (i+400,i+40))
        
        
        submit_btn = wx.Button(panel, label='Submit', pos=(i+200, i+140))
        submit_btn.Bind(wx.EVT_BUTTON, self.on_submit)

        self.cb1.SetOwnForegroundColour(wx.BLUE)
        self.cb2.SetOwnForegroundColour(wx.BLUE)
        self.cb3.SetOwnForegroundColour(wx.BLUE)
        self.cb4.SetOwnForegroundColour(wx.BLUE)
        self.cb5.SetOwnForegroundColour(wx.RED)
        self.cb6.SetOwnForegroundColour(wx.RED)
        self.cb7.SetOwnForegroundColour(wx.RED)
        self.cb8.SetOwnForegroundColour(wx.RED)
        self.cb9.SetOwnForegroundColour(wx.BLUE)
        self.cb10.SetOwnForegroundColour(wx.BLUE)
        self.cb11.SetOwnForegroundColour(wx.BLUE)
        self.cb12.SetOwnForegroundColour(wx.BLUE)
        self.cb13.SetOwnForegroundColour(wx.RED)
        self.cb14.SetOwnForegroundColour(wx.RED)
        self.cb15.SetOwnForegroundColour(wx.RED)
        self.cb16.SetOwnForegroundColour(wx.RED)
        self.cb17.SetOwnForegroundColour('#34a729')
        self.cb18.SetOwnForegroundColour('#34a729')

        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        font = wx.Font(20, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        
        global channelList
        channelList=[]                
                                
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
  		
        self.Bind(wx.EVT_CHECKBOX,self.onChecked) 
        self.Centre()
        self.Show(True)
        
    def onChecked(self,event):
        cb = event.GetEventObject()
        print(cb.GetLabel(),' is clicked',cb.GetValue())
        if cb.GetValue() == True:
            channelList.append(cb.GetLabel())
        if cb.GetValue() == False:
            if cb.GetLabel() in channelList:
                channelList.remove(cb.GetLabel())
        print(channelList)
            
        
    def on_submit(self,event):
        self.Close()
        
    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

        

#----------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------

class MyFrame_referential_a(wx.Frame): #Class definition for GUI 'Channels Referential 1'.   
    def __init__(self):
        super().__init__(parent=None, title='Channels in Referential Montage', size=(600, 300))
        i = 50
        panel = wx.Panel(self)
        self.cb1 = wx.CheckBox(panel, label = 'F7-R',pos = (i+10,i+10))
        self.cb2 = wx.CheckBox(panel, label = 'T3-R',pos = (i+10,i+40))
        self.cb3 = wx.CheckBox(panel, label = 'T5-R',pos = (i+10,i+70))
        self.cb4 = wx.CheckBox(panel, label = 'FP1-R',pos = (i+80,i+10))
        self.cb5 = wx.CheckBox(panel, label = 'F3-R',pos = (i+80,i+40))
        self.cb6 = wx.CheckBox(panel, label = 'C3-R',pos = (i+80,i+70))
        self.cb7 = wx.CheckBox(panel, label = 'P3-R',pos = (i+160,i+10))
        self.cb8 = wx.CheckBox(panel, label = 'O1-R',pos = (i+160,i+40))
        self.cb9 = wx.CheckBox(panel, label = 'FP2-R',pos = (i+160,i+70))
        self.cb10 = wx.CheckBox(panel, label = 'F4-R',pos = (i+240,i+10))
        self.cb11 = wx.CheckBox(panel, label = 'C4-R',pos = (i+240,i+40))
        self.cb12 = wx.CheckBox(panel, label = 'P4-R',pos = (i+240,i+70))
        self.cb13 = wx.CheckBox(panel, label = 'O2-R',pos = (i+320,i+10))
        self.cb14 = wx.CheckBox(panel, label = 'F8-R',pos = (i+320,i+40))
        self.cb15 = wx.CheckBox(panel, label = 'T4-R',pos = (i+320,i+70))
        self.cb16 = wx.CheckBox(panel, label = 'T6-R',pos = (i+400,i+10))
        
        submit_btn = wx.Button(panel, label='Submit', pos=(i+200, i+120))
        submit_btn.Bind(wx.EVT_BUTTON, self.on_submit)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        font = wx.Font(20, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        
        global channelList
        channelList=[]
                        
                                
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
  		
        self.Bind(wx.EVT_CHECKBOX,self.onChecked) 
        self.Centre()
        self.Show(True)
        
    def onChecked(self,event):
        cb = event.GetEventObject()
        print(cb.GetLabel(),' is clicked',cb.GetValue())
        if cb.GetValue() == True:
            channelList.append(cb.GetLabel())
        if cb.GetValue() == False:
            if cb.GetLabel() in channelList:
                channelList.remove(cb.GetLabel())
        print(channelList)
        
    def on_submit(self,event):
        self.Close()
        
    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

        

#----------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------

class MyFrame_transbi_a(wx.Frame): #Class definition for GUI 'Channels Transverse Bipolar 1'.   
    def __init__(self):
        super().__init__(parent=None, title='Channels in Transverse Bipolar Montage', size=(600, 300))
        i = 50
        panel = wx.Panel(self)
        self.cb1 = wx.CheckBox(panel, label = 'F7-FP1',pos = (i+10,i+10))
        self.cb2 = wx.CheckBox(panel, label = 'FP1-FP2',pos = (i+10,i+40))
        self.cb3 = wx.CheckBox(panel, label = 'FP2-F8',pos = (i+10,i+70))
        self.cb4 = wx.CheckBox(panel, label = 'F7-F3',pos = (i+80,i+10))
        self.cb5 = wx.CheckBox(panel, label = 'F3-FZ',pos = (i+80,i+40))
        self.cb6 = wx.CheckBox(panel, label = 'FZ-F4',pos = (i+80,i+70))
        self.cb7 = wx.CheckBox(panel, label = 'F4-F8',pos = (i+160,i+10))
        self.cb8 = wx.CheckBox(panel, label = 'T3-C3',pos = (i+160,i+40))
        self.cb9 = wx.CheckBox(panel, label = 'C3-CZ',pos = (i+160,i+70))
        self.cb10 = wx.CheckBox(panel, label = 'CZ-C4',pos = (i+240,i+10))
        self.cb11 = wx.CheckBox(panel, label = 'C4-T4',pos = (i+240,i+40))
        self.cb12 = wx.CheckBox(panel, label = 'T5-P3',pos = (i+240,i+70))
        self.cb13 = wx.CheckBox(panel, label = 'P3-PZ',pos = (i+320,i+10))
        self.cb14 = wx.CheckBox(panel, label = 'PZ-P4',pos = (i+320,i+40))
        self.cb15 = wx.CheckBox(panel, label = 'P4-T6',pos = (i+320,i+70))
        self.cb16 = wx.CheckBox(panel, label = 'O1-O2',pos = (i+400,i+10))
        
        submit_btn = wx.Button(panel, label='Submit', pos=(i+200, i+120))
        submit_btn.Bind(wx.EVT_BUTTON, self.on_submit)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        global wx_text
        txt = wx_text
        font = wx.Font(20, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        
        global channelList
        channelList=[]
                        
                                
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
  		
        self.Bind(wx.EVT_CHECKBOX,self.onChecked) 
        self.Centre()
        self.Show(True)
        
    def onChecked(self,event):
        cb = event.GetEventObject()
        print(cb.GetLabel(),' is clicked',cb.GetValue())
        if cb.GetValue() == True:
            channelList.append(cb.GetLabel())
        if cb.GetValue() == False:
            if cb.GetLabel() in channelList:
                channelList.remove(cb.GetLabel())
        print(channelList)
    
    def on_submit(self,event):
        self.Close()
        
    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

        

#----------------------------------------------------------------------------------------------
class MyFrame_FreeText(wx.Frame): #Class definition for GUI 'free comment'.   
    def __init__(self):
        super().__init__(parent=None, title='Free Comment', size=(600, 500))
        self.Centre()
        panel = wx.Panel(self)
        
        lbl = wx.StaticText(panel,-1,style = wx.ALIGN_LEFT)
        
        #lab = "Other: "
        #labeltxt = wx.StaticText(panel, label = lab)
        self.freecommentxt = wx.TextCtrl(panel,size = (450,300),style=wx.TE_MULTILINE)
        self.freecommentxt.SetPosition((20, 30))
        font1 = wx.Font(16, wx.ROMAN, wx.NORMAL, wx.NORMAL, False, u'Consolas')
        self.freecommentxt.SetFont(font1)
        self.submit_btn = wx.Button(panel, label='Submit Free Text', pos=(40, 360))
        self.cancel_btn = wx.Button(panel, label='Cancel', pos=(300, 360))
        self.cancel_btn.SetOwnForegroundColour(wx.RED)
        
        self.submit_btn.Bind(wx.EVT_BUTTON, self.on_sub)
        self.cancel_btn.Bind(wx.EVT_BUTTON, self.on_close)
        
        global wx_text
        txt = wx_text
        
        global freecomment
        freecomment = ''

        font = wx.Font(18, wx.ROMAN, wx.NORMAL, wx.NORMAL) 
        lbl.SetFont(font) 
        lbl.SetLabel(txt)
        
                              
        self.Show()
    
    def on_sub(self,event):
        global freecomment
        freecomment = self.freecommentxt.Value
        self.Close()
        
    def on_close(self,event):
        global freecomment
        freecomment = ''
        self.Close()
#----------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------


class MyFrame_remove(wx.Frame):  #Class definition for GUI 'REMOVE EVENT' 
    def __init__(self):
        global wx_text
        super().__init__(parent=None, title='Writing GUI',size=(800, 500))
        panel = wx.Panel(self)        
        my_sizer = wx.BoxSizer(wx.VERTICAL)
        
        lab = "List of Events with their Number of the Event: "
        labeltxt = wx.StaticText(panel, label = lab)
        labeltxt.SetPosition((150, 0))
        self.mlb=wx.ListBox(panel, wx.ID_ANY,wx.Point(150, 20),wx.Size(300,200),remolist,wx.LB_SINGLE)
        
        labevnum = "Event number to delete: "
        labeltxtnum = wx.StaticText(panel, label = labevnum)
        labeltxtnum.SetPosition((170, 240))
        
        self.text_ctrl = wx.TextCtrl(panel)
        self.text_ctrl.SetPosition((300, 235))      
        my_btn = wx.Button(panel, label=wx_text)
        my_btn.SetPosition((150, 275))
        my_btn.Bind(wx.EVT_BUTTON, self.on_press)  
        
        
        panel.SetSizer(my_sizer)
        
        
        self.Bind(wx.EVT_CLOSE, self.closeWindow)  #Bind the EVT_CLOSE event to closeWindow()
        self.Show()

    def closeWindow(self, event):
        self.Destroy() #This will close the app window.

    def on_press(self, event):
        global value
        global software_user_dialogue 
        value = self.text_ctrl.GetValue()
        if not value:                              
            print("User didn't enter anything!")            
        else:                                  
            print('User typed:')            
        self.Close()
 #----------------------------------------------------------------------------------------------
 #----------------------------------------------------------------------------------------------       

def convertTuple(tup):
        # initialize an empty string
    str = ''
    for item in tup:
        str = str + item
    return str
#----------------------------------------------------------------------------------------------
#The main part of the program
ict=[]
#ictals=[]
eventList=[]
con = 1
report_EEG=''

wx_text=''
wx_text='Submit'
nm=''
while nm == '':
    if __name__ == '__main__':
        app = wx.App()
        frame = MyFrame_Welcome() 
        app.MainLoop()
    app=[]; app = wx.App(None)
    del app
    nm=value
    if nm == '':
        wx_text='Wrong Input, Please enter your name'

ict=ict+[eventCounter]
ict=ict+[nm]
#------------------------------------------------------------------------------------- 
#Enter code of ictal episode


wx_text=''
wx_text='Submit'
ictal_episode_code=''
while ictal_episode_code == '':
    if __name__ == '__main__':
        app = wx.App()
        frame = MyFrame_code() 
        app.MainLoop()
    app=[]; app = wx.App(None)
    del app
    ictal_episode_code=value
    if ictal_episode_code == '':
        wx_text='Wrong Input, Please enter the Ictal Code'
          
ictal_episode_code=value
ict=ict+[ictal_episode_code]

#-------edit main--------------------------

file_exists=1
filename='ictal_episode_EEG_' + ictal_episode_code +'.dat'
try:
    f = open(filename, 'rb')
    ict=pickle.load(f)
    montageSection=pickle.load(f)
    eventList=pickle.load(f)
    ictus_EEG=pickle.load(f)
    report_EEG=pickle.load(f)
    f.close()
    #file_exists=1
    print (report_EEG)
    report_EEG='The code of this ictal episode is '+ictal_episode_code+', '
    report_EEG=report_EEG+' It was recorded using the '+ict[0]+' montage, '
    report_EEG=report_EEG+'\nthe patient’s state of vigilance was '+ict[1]+'.'
    #ictus_EEG_x=copy.copy(ictus_EEG)
    #del ictus_EEG
except:
    print ('Software:\nThe file '+filename+' does not exist')   
    file_exists=0

if file_exists == 1:
    wx_text='''   Dear colleague,
    Would you like to edit or ovrewrite the file?'''       
    if __name__ == '__main__':
        app = wx.App()
        frame = MyFrame_editoverwrite()    
        app.MainLoop()
    del app

#------------------------------------------------------------------------------------- 
if file_exists == 0 or ev_editoverwrite == 'Overwrite':
    ict=[]
    report_EEG='The code of this ictal episode is '+ictal_episode_code+', '
    eventList=[]
    sortedEventList=[]
    wx_text=''
    wx_text='''   Dear colleague,
       Please choose the relevant Montage'''    #montage
    if __name__ == '__main__':
        app = wx.App()
        frame = MyFrame_montage()    
        app.MainLoop()
    app=[]; app = wx.App(None)
    del app
    report_EEG=report_EEG+' It was recorded using the '+ev_montage+' montage, '
    ict=ict+[ev_montage]


    wx_text='''   Dear colleague, 
       Please select the vigilance state of seizure beginning'''     #vigilancee  
    if __name__ == '__main__':
        app = wx.App()
        frame = MyFrame_vigilance()    
        app.MainLoop()
    del app
    report_EEG=report_EEG+'\nthe patient’s state of vigilance was '+ev_vigilance+'.'
    ict=ict+[ev_vigilance]




#   Event loop -------------

while con == 1:
    event = []
    wx_text='''   Dear colleague,
    Please select the type of electrographic event'''        
    if __name__ == '__main__':
        app = wx.App()
        frame = MyFrame_electrographic_events()    
        app.MainLoop()
    del app
    
    con=endloop
    if con == 0:
        break
    
    event.append(eventCounter)
    event.append(ev_electrographic)
    
# --------------------------    Time Section -------------------------------------------------------------------
    wx_text='''Submit'''
    
    evt_timing=[]
    validTime=0
    while validTime == 0:
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_timing_selector()    
            app.MainLoop()
        del app
        timeS=0
        timeE=0
        if hh1!='' and hh2!='' and mm1!='' and mm2!='' and ss1!='' and ss2!='':
            timeS=0
            timeS+=3600*int(hh1)
            timeS+=60*int(mm1)
            timeS+=int(ss1)
            
            timeE=0
            timeE+=3600*int(hh2)
            timeE+=60*int(mm2)
            timeE+=int(ss2)
        
        #print(int(mm1) < 60)
        
        if hh1=='' or hh2=='' or mm1=='' or mm2=='' or ss1=='' or ss2=='':
            validTime=0
            wx_text='''Wrong time input'''
        elif int(mm1) < 0 and int(mm1) >= 60 and int(mm2) < 0 and int(mm2) >= 60 and int(ss1) < 0 and int(ss1) >= 60 and int(ss2) < 0 and int(ss2) >= 60:
            validTime=0
            wx_text='''Wrong time input'''
        elif timeS > timeE:
            validTime=0
            wx_text='''Wrong time input'''
        else:
            finaltime1=""+str(hh1)+":"+str(mm1)+":"+str(ss1)
            finaltime2=""+str(hh2)+":"+str(mm2)+":"+str(ss2)
            evt_timing=[finaltime1,finaltime2]
            validTime=1

# --------------------------    Time Section -------------------------------------------------------------------


    #event_timing=eventtiming(nm)
    #  channels acorrding to Montage Section 
    wx_text=''
    if __name__ == '__main__':
        app = wx.App()
        if montageSection == 1:
            wx_text='Choose channels in Double Banana Montage'
            frame = MyFrame_banana_a()
        elif montageSection == 2:
            wx_text='Choose channels in Transverse Bipolar Montage'
            frame = MyFrame_transbi_a()
        else:
            wx_text='Choose channels in Referential Montage'
            frame = MyFrame_referential_a()
        app.MainLoop()
    app=[]; app = wx.App(None)
    del app
    
    #event_timing=""+str(timeS)+":"
    event.append(evt_timing)
    event.append(timeS)
    event.append(channelList)
    
    if ev_electrographic == 'Wave sequence':
        wx_text='''   Dear colleague,
        Please select the wave sequence'''            
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_wave_sequence()
            app.MainLoop()
        del app
        event.append(wave)
        
    if ev_electrographic == 'Sharp transients':
        wx_text='''   Dear colleague,
        Please select the type of sharp transients (if relevant, how many per second)'''        
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_sharp_transients()    
            app.MainLoop()
        del app
        event.append(sharpVal)
        
    if ev_electrographic == 'Global EEG change':
        wx_text='''   Dear colleague,
        Please select the global EEG state change'''        
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_global_EEG_state_change()    
            app.MainLoop()
        del app
        event.append(global_eeg_val)
        
    if ev_electrographic == 'Other EEG change':
        wx_text='''   Dear colleague,
        Please select the other EEG changes'''        
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_other_EEG_changes()    
            app.MainLoop()
        del app
        event.append(other_EEG_val)
        
    if ev_electrographic == 'ECG change':
        wx_text='''   Dear colleague,
        Please select the type of ECG changes'''        
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_ECG_changes()    
            app.MainLoop()
        del app
        event.append(ec_ChangeVal)
    
    if ev_electrographic == 'Artifact':
        wx_text='''   Dear colleague,
        Please select the type of artifacts'''
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_artifacts()    
            app.MainLoop()
        del app
        event.append(artifacts_val)
        

# --------- rythm is opened just if we choose wave sequence   
    waveFlag=0
    if ev_electrographic == 'Wave sequence':
        wx_text='''   Dear colleague,
        Please select the wave rhythmicity'''       
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_rhythmicity()    
            app.MainLoop()
        del app
        waveFlag=1
        event.append(rythm)
    if waveFlag == 0:
        event.append('')
        
    
# --------- dynamics is opened just if we choose wave sequence or Sharp transients
    dynamFlag=0
    dynamicList=[]
    if ev_electrographic == 'Wave sequence' or ev_electrographic == 'Sharp transients':
        wx_text='''   Dear colleague,
        Please select the type of dynamics'''        
        if __name__ == '__main__':
            app = wx.App()
            frame = MyFrame_dynamics()   
            app.MainLoop()
        del app
        dynamFlag=1
        event.append(dynamicList)
    if dynamFlag == 0:
        event.append([])
        
        
    x=['']*9
    if 'Spatial Build Up' in dynamicList:
        #  re-open channels acorrding to Montage Section after selecting spatial checkbox
        wx_text=''
        if __name__ == '__main__':
            app = wx.App()
            if montageSection == 1:
                wx_text='Ending channels in Double Banana Montage'
                frame = MyFrame_banana_a()
            elif montageSection == 2:
                wx_text='Ending channels in Transverse Bipolar Montage'
                frame = MyFrame_transbi_a()
            else:
                wx_text='Ending channels in Referential Montage'
                frame = MyFrame_referential_a()
            app.MainLoop()
        app=[]; app = wx.App(None)
        del app
        event.append(channelList)
        
    #print(event)
    
    eventList.append(event)
    sortedEventList=sorted(eventList, key=itemgetter(3))
    indexinList=1    
    for x in sortedEventList:
        x[0]=str(indexinList)
        indexinList=indexinList+1
        
    print(sortedEventList)
    
print("loop ended")

print('length: ',len(sortedEventList))

    
#------remove events------------------

remolist = []
removeIndex=1
wx_text=nm+  ''', if you want to remove the event, please write its number and
push the button, otherwise write  zero and push the buttton'''
while removeIndex != 0:
    remolist = []
    for x in sortedEventList:
        evNUM=str(x[0])
        frType=x[1]
        stTime=str(x[2][0])
        enTime=str(x[2][1])
        ev=''+evNUM+' '+frType+' '+stTime+'-'+enTime
        remolist.append(ev)
    if __name__ == '__main__':
        app = wx.App()
        frame = MyFrame_remove()  
        app.MainLoop()
    app=[]; app = wx.App(None)
    del app
    removeIndex=int(int(value)-1)
    if removeIndex < len(sortedEventList) and removeIndex >= 0:
        print(' inside:',removeIndex)
        sortedEventList.pop(removeIndex)
        wx_text='Event '+str(removeIndex+1)+' removed succesfully! , you can choose to remove another event or press 0 to exit.'
        if removeIndex == 0:
            removeIndex=1
    else:
        wx_text='Wrong Input, please Enter Event number Correct its between 1 to '+str(len(sortedEventList))+'.'
    if removeIndex == -1:
        print(' outside:',removeIndex)
        removeIndex=0


#------- Free Comment Section ---------------------------------

wx_text=nm+''', do you want to add a free Comment?'''
if __name__ == '__main__':
    app = wx.App()
    frame = MyFrame_FreeText()  
    app.MainLoop()
app=[]; app = wx.App(None)
del app




#---------generate file-----------------

report_EEG=report_EEG+'\nThis ictal episode includes the following events:\n\n'


#-----------------------------------------------------

#Event number [1] 00:00:02-00:00:58 frequency bands event
indexinList=1
for x in sortedEventList:
    evNUM=str(x[0])
    stTime=str(x[2][0])
    enTime=str(x[2][1])
    frType=x[1]
    report_EEG=report_EEG+'Event number '+str(indexinList)+' '+stTime+'-'+enTime+' '+frType+' event.\n'
    indexinList=indexinList+1


report_EEG=report_EEG+'\n\nThe detailed description of the ictal episode:'

spatialexist=0
indexinList=1

for x in sortedEventList:
    evNUM=str(x[0])
    stTime=str(x[2][0])
    enTime=str(x[2][1])
    frType=x[1]
    wave=x[5]
    rythm=x[6]
    
    report_EEG=report_EEG+'\n\nEvent number '+str(indexinList)+' '+stTime+'-'+enTime+' '+frType+' event:\n'
    report_EEG=report_EEG+'1) '+wave+', '+rythm
    
    if x[4] != []:
        report_EEG=report_EEG+'\n2) In Channels:'
        for ch in x[4]:
            report_EEG=report_EEG+' '+ch
    
    if frType == 'Wave sequence' or frType == 'Sharp transients':
        if x[7] != []:
            report_EEG=report_EEG+'\n3) Dynamics: '
            for ch in x[7]:
                if ch == 'Spatial Build Up':
                    spatialexist=1
                if ch != 'Spatial Build Up':
                    report_EEG=report_EEG+' '+ch
            if spatialexist == 1:
                report_EEG=report_EEG+', Spatial Build Up: Ending channels: '
                if len(x)<9:
                    x=x+['']
                for ch in x[8]:
                    report_EEG=report_EEG+' '+ch
    indexinList=indexinList+1
    del x
    

if freecomment != '':
    report_EEG=report_EEG+'\n\n The final free text comment is: '+freecomment+'.\n\n'
else:
    report_EEG=report_EEG+'\n\n There is no final free text comment.\n\n'



text_file=open('ictal_episode_EEG_' + ictal_episode_code + '.txt', "w", encoding='utf-8')
text_file.write(report_EEG)
text_file.close()

ictus_EEG=copy.copy(sortedEventList)
save_variable_indat(ictus_EEG,montageSection,report_EEG,eventList,ictal_episode_code) 
        
wx_text=nm+''', thank you for finalizing ictal episode EEG interpretation
Please,  push the button "Exit" to close EEG Encoder.'''
ev_exit=''
if __name__ == '__main__':
    app = wx.App()
    frame = MyFrame_exit()    
    app.MainLoop()
app=[]; app = wx.App(None)
del app
if ev_exit==1:
    sys.exit()
    
    
    
    
    
    
    
    