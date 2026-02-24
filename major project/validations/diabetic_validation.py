derror=[]
def dvalidation(Age,Gender,BMI,Blood_Pressure ,FBS, HbA1c ,Family_History_of_Diabetes, Smoking , Diet , Exercise):
    derror.clear()
    if Age!='' and Gender!='' and BMI!='' and Blood_Pressure!='' and FBS!='' and HbA1c!='' and Family_History_of_Diabetes!='' and Smoking !='' and Diet!='' and Exercise!='':

        if not Age.isdigit():
            derror.append("Age must be a whole number.")
        else:
            if not 1<=int(Age)<110:
               derror.append("Age should be more than or equalto 1 and less than or equalto 110.") 

        if not Gender.isdigit():
            derror.append("Gender must be a whole number.")
        else:
           if not (int(Gender)==0 or int(Gender)==1):
               derror.append("Gender should be either 1(Male) or 0(Female)")

        if not is_float(BMI):
            derror.append("BMI must be a number.")
        else:
            if not 18.5<=float(BMI)<70:
               derror.append("BMI should be grearter than 18.5 and less than or equal to 70.")
    
        if not Blood_Pressure.isdigit():
            derror.append("Blood pressure must be a whole number.")
        else:
            if not (int(Blood_Pressure)==0 or int(Blood_Pressure)==1):
               derror.append("Blood pressure should be either 1(True) or 0(False)")

        if not is_float(FBS):
            derror.append("FBS must be a number.")
        else:
            if not 70<=float(FBS)<300:
               derror.append("FBS should be grearter than 70 and less than or equal to 300.")

        if not is_float(HbA1c):
            derror.append("Hemoglobin A1c(HbA1c) must be a number.")
        else:
            if not 2.5<=float(HbA1c)<8:
               derror.append("Hemoglobin A1c(HbA1c) should be more than or equal to 2.5 and less than 8")

        if not Family_History_of_Diabetes.isdigit():
            derror.append("Family History of Diabetes must be a whole number.")
        else:
            if not (int(Family_History_of_Diabetes)==0 or int(Family_History_of_Diabetes)==1):
               derror.append("Family History of Diabates should be either 1(True) or 0(False)")
        
        if not Smoking.isdigit():
            derror.append("Smoking must be a whole number.")
        else:
            if not (int(Smoking)==0 or int(Smoking)==1):
               derror.append("Smoking should be be either 1(True) or 0(False).")
           
        if not Diet.isdigit():
            derror.append("Diet must be a whole number.")
        else:
            if not (int(Diet)==0 or int(Diet)==1):
               derror.append("Diet should be be either 1(True) or 0(False).")

        if not Exercise.isdigit():
            derror.append("Exercise must be a whole number.")
        else:
            if not (int(Exercise)==0 or int(Exercise)==1):
               derror.append("Exercise should be be either 1(True) or 0(False).")

    else:
        derror.append("Fields Shouldnot be NULL.")


    if len(derror)==0:
        return True
    else:
        return False

def is_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False