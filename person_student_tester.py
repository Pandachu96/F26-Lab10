import person


my_person = person.Person('Alice', 40)
my_student = person.Student('Bob', 20, 'S12345')
my_person.display_info()
my_student.display_student_info()

my_student.display_info()
# The Student class inherits the display_info() method from the Person class
# using its own instance variables.