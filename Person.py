class Person:
    def __init__(self,name:str,address:str):
        self._name = name
        self._address = address
    def getName(self)->str:
        return self._name
    def getAddress(self)->str:
        return self._address
    def setAddress(self,address)->str:
        self._address = address
    def toString(self):
        return f"{self._name,self._address}"

person = Person("bob","Delaware")
print(person.toString())
print(person.getName())
print(person.getAddress())
person.setAddress("New York")
print(person.getAddress())




