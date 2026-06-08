grado= int(input("que temperatura deseas ingrear"))
ele= int(input("quieres pasarlo de grado F a grado C. 1)Si 2)No, quiero pasarlo al reves" ))
if ele==2:
    gradof= (grado+32) *1.8
    print("la conversion dio:", gradof)
else:
    gradoc= (grado- 32) /1.8
    print("la conversion dio:", gradoc)