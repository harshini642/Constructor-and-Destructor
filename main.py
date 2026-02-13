# Write a program to create a class with the name employee and create a constructor and destructor.
#  Then, create an object for that class and delete the object.

class employee:
    def __init__(self,name,id,designation):
        self.name=name
        self.id=id
        self.designation=designation
    def display(self):
        print("My name is",self.name,"\nMy id is",self.id,"\nMy designation is",self.designation)
    def __del__(self):
        print("The object has been destroyed")
e=employee("Harshini",632971,"Engineer")
e.display()
del e   