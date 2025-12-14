class Temperature:
    def __init__(self, y):
        self.__celsius=y
    @property #Getter method
    def celsius(self):
        return self.__celsius
    @celsius.setter #Setter method
    def celsius(self, value):
        self.__celsius=value
    @celsius.deleter
    def celsius(self):
        del self.__celsius
        print("x")


if __name__=="__main__":
    d=Temperature(24.0)
    print(d.celsius)
    d.celsius=100.0
    print(d.celsius)
    # del d.celsius #calling deleter
    # print(d.celsius)
    print(d._Temperature__celsius) #backdoor entry to private variable