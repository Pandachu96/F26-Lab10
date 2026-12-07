import person


my_person = person.Person('Alice', 40)
my_student = person.Student('Bob', 20, 'S12345')
my_person.display_info()
my_student.display_student_info()

my_student.display_info()
# Even though display_info() was created inside the Person class,
# it uses the instance variables that was overidden by the super class.