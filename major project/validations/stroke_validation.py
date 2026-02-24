serror=[]
def stvalidation(sex, age, hypertension, heart_disease, ever_married, work_type, Residence_type, avg_glucose_level, bmi, smoking_status):
    serror.clear()
    if age!='' and sex!='' and hypertension!='' and heart_disease!='' and ever_married!='' and work_type!='' and Residence_type!='' and avg_glucose_level!='' and bmi!='' and smoking_status!='':

        if not age.isdigit():
            serror.append("Age field can't be a CHAR")
        else:
            if not 1<=int(age)<110:
               serror.append("Age should be more than or equalto 1 and less than or equalto 110.") 
        
        if not sex.isdigit():
            serror.append("sex field can't be a CHAR")
        else:
            if not (int(sex)==0 or int(sex)==1):
               serror.append("Sex should be eigther 1(Male) or 0(Female)")

        if not hypertension.isdigit():
            serror.append("hypertension field can't be a CHAR")
        else:
            if not (int(hypertension)==0 or int(hypertension)==1):
               serror.append("hypertension should be eighter 1(True) or 0(False).")

        if not heart_disease.isdigit():
            serror.append("heart_disease field can't be a CHAR")
        else:
            if not (int(heart_disease)==0 or int(heart_disease)==1):
               serror.append("heart_disease should be eighter 1(True) or 0(False).")
        
        if not ever_married.isdigit():
            serror.append("ever_married field can't be a CHAR")
        else:
            if not (int(ever_married)==0 or int(ever_married)==1):
               serror.append("ever_married should be eighter 1(True) or 0(False).")

        if not work_type.isdigit():
            serror.append("work_type field can't be a CHAR")
        else:
            if not (int(work_type)==4 or int(work_type)==1 or int(work_type)==2 or int(work_type)==3):
               serror.append("work_type should be eighter 1,2,3 or 4.")
        
        if not Residence_type.isdigit():
            serror.append("Residence_type field can't be a CHAR")
        else:
            if not (int(Residence_type)==0 or int(Residence_type)==1):
               serror.append("Residence_type should be eighter 1(True) or 0(False).")

        if not is_float(avg_glucose_level):
            serror.append("avg_glucose_level field can't be a CHAR")
        else:
            if not 70.1<=float(avg_glucose_level)<=300:
               serror.append("avg_glucose_level should be more than or equalto 70.1 and less than 300")

        if not is_float(bmi):
            serror.append("bmi field can't be a CHAR")
        else:
            if not 18.5<=float(bmi)<=60:
               serror.append("bmi should be more than or equalto 18.5 and less than 60")
            
        if not smoking_status.isdigit():
            serror.append("smoking_status field can't be a CHAR")
        else:
            if not (int(smoking_status)==0 or int(smoking_status)==1):
               serror.append("smoking_status should be eighter 1(True) or 0(False).")


    else:
        serror.append("Fields Shouldnot be NULL.")


    if len(serror)==0:
        return True
    else:
        return False

def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False