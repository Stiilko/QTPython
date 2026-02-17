from parent_class import Parent, Child
from new_child import child_surcharge

_p1 = Parent(10)
_p2 = Parent(15)
Parent.name = "again"
print(_p1.name)
print(_p2.name)

_p1.name ="this is p1"
_p2.name = "this is p2"
print(_p1.name)
print(_p2.name)

Parent.name = "Change"
print(_p1.name)
print(_p2.name)


# child = Child("tutu", 10)
# child.display_attributes()
c = Child("Alice", 15)
d = Child("Tom", 40)

c.display_attributes()
d.display_attributes()

test = child_surcharge(10)
_p1.greet()
test.greet()

test.check_id(10)
test.check_id("salut")