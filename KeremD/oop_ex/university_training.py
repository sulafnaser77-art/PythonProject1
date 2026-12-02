from KeremD.oop_ex.lecture_object import Leacture
from KeremD.oop_ex.student_object import Student

first_student=Student (26,"Sulaf Naseralden")
grades_1=[98,89,77,90,85]
avg_first_student=first_student.calc_avg("Sulaf Naseralden",grades_1)
second_student=Student(20,"Raslan Naseralden")
grades_2=[87,82,90,98,55]
avg_second_student=second_student.calc_avg("Raslan Naseralden",grades_2)
avg_of_lecture=Leacture("Gasan Halabi","Math")
total_avg=avg_of_lecture.calc_avg_course(avg_first_student,avg_second_student)



