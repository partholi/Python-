class My_value:
    def __init__(self , value):
        self._value = value

    def value(self):
        print(f"your value is {self._value}") 

    @property
    def ten_value(self):
        return 10*self._value        
    
    @ten_value.setter
    def ten_value(self , value):
        self._value = value/10



value_is = My_value(20)
print(value_is.ten_value)
value_is.ten_value(89)
value_is.value()

