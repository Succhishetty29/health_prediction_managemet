herror=[]
def hvalidation(age, sex, cp, trestbps, chol, fbs, restecg,thalach,exang,oldpeak,slope,ca,thal):
    herror.clear()
    if age!='' and sex!='' and cp!='' and trestbps!='' and chol!='' and fbs!='' and restecg!='' and thalach!='' and exang!='' and oldpeak!='' and slope!='' and ca!='' and thal!='':

        if not age.isdigit():
            herror.append("Age field can't be a CHAR")
        else:
            if not 1<=int(age)<110:
               herror.append("Age should be more than or equalto 1 and less than or equalto 110.") 
        
        if not sex.isdigit():
            herror.append("sex field can't be a CHAR")
        else:
            if not (int(sex)==0 or int(sex)==1):
               herror.append("Sex should be eigther 1(Male) or 0(Female)")

        if not cp.isdigit():
            herror.append("CP field can't be a CHAR")
        else:
            if not 0<=int(cp)<=3:
               herror.append("CP should be more than or equalto 0 and less than or equalto 3.")

        if not trestbps.isdigit():
            herror.append("Resting Blood Pressure field can't be a CHAR")
        else:
            if not 80<=int(trestbps)<=180:
               herror.append("Resting Blood Pressure should be more than or equalto 80 and less than or equalto 180.")
        
        if not chol.isdigit():
            herror.append("Serum Cholestoral field can't be a CHAR")
        else:
            if not 160<=int(chol)<=300:
               herror.append("Serum Cholestoralshould be more than or equalto 160 and less than or equalto 300.")
        
        if not is_float(oldpeak):
            herror.append("ST depression induced by exercise field can't be a CHAR")
        else:
            if not 0<=float(oldpeak)<=3.5:
               herror.append("ST depression induced by exercise should be more than or equalto 0 and less than 3.5")

        if not fbs.isdigit():
            herror.append("Fasting Blood Sugar field can't be a CHAR")
        else:
            if not (int(fbs)==0 or int(fbs)==1):
               herror.append("Fasting Blood Sugar should be eighter 1(True) or 0(False).")
        
        if not restecg.isdigit():
            herror.append("Resting Electrocardiographic field can't be a CHAR")
        else:
            if not (int(restecg)==0 or int(restecg)==1):
               herror.append("Resting Electrocardiographic should be eighter 1(True) or 0(False).")

        if not exang.isdigit():
            herror.append("Exercise Induced Angina field can't be a CHAR")
        else:
            if not (int(exang)==0 or int(exang)==1):
               herror.append("Exercise Induced Angina should be eighter 1(True) or 0(False).")

        if not slope.isdigit():
            herror.append("slope field can't be a CHAR")
        else:
            if not (int(slope)==0 or int(slope)==1 or int(slope)==2):
               herror.append("slope should be eighter 0,1 or 2.")

        if not ca.isdigit():
            herror.append("ca field can't be a CHAR")
        else:
            if not (int(ca)==0 or int(ca)==1 or int(ca)==2 or int(ca)==3):
               herror.append("ca should be eighter 0,1,2 or 3.")
        
        if not thal.isdigit():
            herror.append("thal field can't be a CHAR")
        else:
            if not (int(thal)==0 or int(thal)==1 or int(thal)==2):
               herror.append("thal should be eighter 0,1 or 2.")

        if not thalach.isdigit():
            herror.append("thalach field can't be a CHAR")
        else:
            if not 60<=int(thalach)<=220:
               herror.append("thalach should be more than or equalto 60 and less than or equalto 220.")

        

    else:
        herror.append("Fields Shouldnot be NULL.")


    if len(herror)==0:
        return True
    else:
        return False

def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False