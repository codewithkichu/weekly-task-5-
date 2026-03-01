# Online Learning Platform (Abstraction + Inheritance) - User Input Version

from abc import ABC, abstractmethod


class Course(ABC):
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    @abstractmethod
    def course_details(self):
        pass



class ProgrammingCourse(Course):
    def course_details(self):
        print("\n=== Programming Course ===")
        print("Course Name:", self.course_name)
        print("Duration:", self.duration)
        print("Focus: Coding, Data Structures, Projects")



class DesignCourse(Course):
    def course_details(self):
        print("\n=== Design Course ===")
        print("Course Name:", self.course_name)
        print("Duration:", self.duration)
        print("Focus: UI/UX, Graphic Tools, Creativity")



class MarketingCourse(Course):
    def course_details(self):
        print("\n=== Marketing Course ===")
        print("Course Name:", self.course_name)
        print("Duration:", self.duration)
        print("Focus: SEO, Social Media, Branding")




print("===== Online Learning Platform =====")
print("1. Programming Course")
print("2. Design Course")
print("3. Marketing Course")

choice = int(input("Select Course Type (1/2/3): "))
course_name = input("Enter Course Name: ")
duration = input("Enter Course Duration (e.g., 3 Months): ")

if choice == 1:
    course = ProgrammingCourse(course_name, duration)
elif choice == 2:
    course = DesignCourse(course_name, duration)
elif choice == 3:
    course = MarketingCourse(course_name, duration)
else:
    print("Invalid Choice!")
    exit()

course.course_details()