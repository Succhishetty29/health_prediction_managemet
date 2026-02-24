def validation(list):
    count=0
    for i in list:
        if i!='':
            #if i.isdigit():
                count=count+1
            #else:
                #return False
        else:
            return False
    if count==len(list):
        return True
