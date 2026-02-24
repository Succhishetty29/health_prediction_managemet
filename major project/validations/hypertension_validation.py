hyerror=[]
def hyvalidation(age, sex, cp, trestbps, chol, fbs, restecg,thalach,exang,oldpeak,slope,ca,thal):
    hyerror.clear()
    if age!='' and sex!='' and cp!='' and trestbps!='' and chol!='' and fbs!='' and restecg!='' and thalach!='' and exang!='' and oldpeak!='' and slope!='' and ca!='' and thal!='':

        if not age.isdigit():
            hyerror.append("Age field can't be a CHAR")
        else:
            if not 1<=int(age)<110:
               hyerror.append("Age should be more than or equalto 1 and less than or equalto 110.") 
        
        if not sex.isdigit():
            hyerror.append("sex field can't be a CHAR")
        else:
            if not (int(sex)==0 or int(sex)==1):
               hyerror.append("Sex should be eigther 1(Male) or 0(Female)")

        if not cp.isdigit():
            hyerror.append("CP field can't be a CHAR")
        else:
            if not 0<=int(cp)<=3:
               hyerror.append("CP should be more than or equalto 0 and less than or equalto 3.")

        if not trestbps.isdigit():
            hyerror.append("Trestbps field can't be a CHAR")
        else:
            if not 80<=int(trestbps)<=180:
               hyerror.append("Trestbps should be more than or equalto 80 and less than or equalto 180.")
        
        if not chol.isdigit():
            hyerror.append("Chol field can't be a CHAR")
        else:
            if not 160<=int(chol)<=300:
               hyerror.append("Chol should be more than or equalto 160 and less than or equalto 300.")
        
        if not is_float(oldpeak):
            hyerror.append("oldpeak field can't be a CHAR")
        else:
            if not 0<=float(oldpeak)<=3.5:
               hyerror.append("oldpeak should be more than or equalto 0 and less than 2.5")

        if not fbs.isdigit():
            hyerror.append("FBS field can't be a CHAR")
        else:
            if not (int(fbs)==0 or int(fbs)==1):
               hyerror.append("FBS should be eighter 1(True) or 0(False).")
        
        if not restecg.isdigit():
            hyerror.append("restecg field can't be a CHAR")
        else:
            if not (int(restecg)==0 or int(restecg)==1):
               hyerror.append("restecg should be eighter 1(True) or 0(False).")

        if not exang.isdigit():
            hyerror.append("exang field can't be a CHAR")
        else:
            if not (int(exang)==0 or int(exang)==1):
               hyerror.append("exang should be eighter 1(True) or 0(False).")

        if not slope.isdigit():
            hyerror.append("slope field can't be a CHAR")
        else:
            if not (int(slope)==0 or int(slope)==1 or int(slope)==2):
               hyerror.append("slope should be eighter 0,1 or 2.")

        if not ca.isdigit():
            hyerror.append("ca field can't be a CHAR")
        else:
            if not (int(ca)==0 or int(ca)==1 or int(ca)==2 or int(ca)==3):
               hyerror.append("ca should be eighter 0,1,2 or 3.")
        
        if not thal.isdigit():
            hyerror.append("thal field can't be a CHAR")
        else:
            if not (int(thal)==0 or int(thal)==1 or int(thal)==2):
               hyerror.append("thal should be eighter 0,1 or 2.")

        if not thalach.isdigit():
            hyerror.append("thalach field can't be a CHAR")
        else:
            if not 1<=int(thalach)<=220:
               hyerror.append("thalach should be more than or equalto 1 and less than or equalto 220.")

        

    else:
        hyerror.append("Fields Shouldnot be NULL.")


    if len(hyerror)==0:
        return True
    else:
        return False

def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False