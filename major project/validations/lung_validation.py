luerror=[]
def luvalidation(sex, age,SMOKING, YELLOW_0INGERS, ANXIETY, PEER_PRESSURE, CHRONIC_DISEASE,FATIGUE,ALLERGY,WHEEZING, ALCOHOL_CONSUlING,COUGHING,SHORTNESS_of_BREATH,SWALLOWING_DIFFCULTY,CHEST_PAIN):
    luerror.clear()
    if age!='' and sex!='' and SMOKING!='' and YELLOW_0INGERS!='' and ANXIETY!='' and PEER_PRESSURE!='' and CHRONIC_DISEASE!='' and FATIGUE!='' and WHEEZING!='' and ALLERGY!=''and ALCOHOL_CONSUlING!='' and COUGHING!='' and SHORTNESS_of_BREATH!='' and SWALLOWING_DIFFCULTY!='' and CHEST_PAIN!='':

        if not age.isdigit():
            luerror.append("Age field can't be a CHAR")
        else:
            if not 1<=int(age)<110:
               luerror.append("Age should be more than or equalto 1 and less than or equalto 110.") 
        
        if not sex.isdigit():
            luerror.append("Gender field can't be a CHAR")
        else:
            if not (int(sex)==0 or int(sex)==1):
               luerror.append("Gender should be eigther 1(Male) or 0(Female)")

        if not SMOKING.isdigit():
            luerror.append("SMOKING field can't be a CHAR")
        else:
            if not (int(SMOKING)==0 or int(SMOKING)==1):
               luerror.append("SMOKING should be eighter 1(True) or 0(False).")
        
        if not YELLOW_0INGERS.isdigit():
            luerror.append("YELLOW_0INGERS field can't be a CHAR")
        else:
            if not (int(YELLOW_0INGERS)==0 or int(YELLOW_0INGERS)==1):
               luerror.append("YELLOW_0INGERS should be eighter 1(True) or 0(False).")
        
        if not ANXIETY.isdigit():
            luerror.append("ANXIETY field can't be a CHAR")
        else:
            if not (int(ANXIETY)==0 or int(ANXIETY)==1):
               luerror.append("ANXIETY should be eighter 1(True) or 0(False).")
        
        if not PEER_PRESSURE.isdigit():
            luerror.append("PEER_PRESSURE field can't be a CHAR")
        else:
            if not (int(PEER_PRESSURE)==0 or int(PEER_PRESSURE)==1):
               luerror.append("PEER_PRESSURE should be eighter 1(True) or 0(False).")
        
        if not CHRONIC_DISEASE.isdigit():
            luerror.append("CHRONIC_DISEASE field can't be a CHAR")
        else:
            if not (int(CHRONIC_DISEASE)==0 or int(CHRONIC_DISEASE)==1):
               luerror.append("CHRONIC_DISEASE should be eighter 1(True) or 0(False).")
        
        if not FATIGUE.isdigit():
            luerror.append("FATIGUE field can't be a CHAR")
        else:
            if not (int(FATIGUE)==0 or int(FATIGUE)==1):
               luerror.append("FATIGUE should be eighter 1(True) or 0(False).")
        
        if not ALLERGY.isdigit():
            luerror.append("ALLERGY field can't be a CHAR")
        else:
            if not (int(ALLERGY)==0 or int(ALLERGY)==1):
               luerror.append("ALLERGY should be eighter 1(True) or 0(False).")
        
        if not WHEEZING.isdigit():
            luerror.append("WHEEZING field can't be a CHAR")
        else:
            if not (int(WHEEZING)==0 or int(WHEEZING)==1):
               luerror.append("WHEEZING should be eighter 1(True) or 0(False).")
        
        if not ALCOHOL_CONSUlING.isdigit():
            luerror.append("ALCOHOL_CONSUlING field can't be a CHAR")
        else:
            if not (int(ALCOHOL_CONSUlING)==0 or int(ALCOHOL_CONSUlING)==1):
               luerror.append("ALCOHOL_CONSUlING should be eighter 1(True) or 0(False).")
        
        if not COUGHING.isdigit():
            luerror.append("COUGHING field can't be a CHAR")
        else:
            if not (int(COUGHING)==0 or int(COUGHING)==1):
               luerror.append("COUGHING should be eighter 1(True) or 0(False).")
        
        if not SHORTNESS_of_BREATH.isdigit():
            luerror.append("SHORTNESS_of_BREATH field can't be a CHAR")
        else:
            if not (int(SHORTNESS_of_BREATH)==0 or int(SHORTNESS_of_BREATH)==1):
               luerror.append("SHORTNESS_of_BREATH should be eighter 1(True) or 0(False).")
        
        if not SWALLOWING_DIFFCULTY.isdigit():
            luerror.append("SWALLOWING_DIFFCULTY field can't be a CHAR")
        else:
            if not (int(SWALLOWING_DIFFCULTY)==0 or int(SWALLOWING_DIFFCULTY)==1):
               luerror.append("SWALLOWING_DIFFCULTY should be eighter 1(True) or 0(False).")
        
        if not CHEST_PAIN.isdigit():
            luerror.append("CHEST_PAIN field can't be a CHAR")
        else:
            if not (int(CHEST_PAIN)==0 or int(CHEST_PAIN)==1):
               luerror.append("CHEST_PAIN should be eighter 1(True) or 0(False).")
        


    else:
        luerror.append("Fields Shouldnot be NULL.")


    if len(luerror)==0:
        return True
    else:
        return False

def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False