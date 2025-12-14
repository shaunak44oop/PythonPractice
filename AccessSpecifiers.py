class Parent:
    def __init__(self):
        self.public="public"
        self.__variable1="private"#private variable unable to access without getter/setter
        self._variable2="protected"#protected variable, single underscore

    def get_private(self):
        return self.__variable1

    def set_private(self, xyz):
        self.__variable1=xyz

    def print(self):
        print(self.__variable1)

    def __private_method(self):
        print(self.__variable1)

    def _protected_method(self):
        print(self._variable2)

if __name__=="__main__":
    obj1 = Parent()
    obj1.public="Shaunak"#public variable access
    obj1.print()
    obj1._protected_method()
    obj1.set_private("1234")#get
    print(obj1.get_private())#set
