def Fahrenheit_to_Celsius(temp):
    res=(temp-32)/1.8
    return res
def Celsius_to_Fahrenheit(temp):
    res=(temp*1.8)+32
    return res
temp=float(input("Enter the Value: "))
degree=input("Enter the degrees:")
if degree.upper() == 'C':
    res=Celsius_to_Fahrenheit(temp)
    print("Temperature in Fahrenheit is :",res)
if degree.upper() == 'F':
    res=Fahrenheit_to_Celsius(temp)
    print("Temperate in celsius is: ",res)
