from django.db import models
from django.db.models import Q

# Create your models here.

class Department(models.Model):

    name = models.CharField(max_length=50)
    code = models.CharField(max_length=50,unique=True)
    creatd_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

class Course(models.Model):

    title = models.CharField(max_length=150)
    code = models.CharField(max_length=50,unique=True)
    department= models.ForeignKey(
        Department,
        on_delete = models.CASCADE,
        related_name="courses",
    )
    credits =  models.PositiveIntegerField(default=3)

    def __str__(self):
        return f"{self.code} - {self.title}"


class Skill(models.Model):
    name = models.CharField(max_length=50,unique=True)

    def __str__(self):
        return f"{self.name}"


class Student(models.Model):

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(marks__gte=0) & Q(marks__lte=100),
                name = "student_marks_between_0_and_100",
            )
        ]


    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=100)
    department = models.ForeignKey(
            Department,
            on_delete = models.SET_NULL,
            null=True,
            blank=True,
            related_name="students",
    )

    course = models.ForeignKey(
        Course,
        on_delete= models.SET_NULL,
        null= True,
        blank=True,
        related_name="students"
    )
    skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name="students",
    )
    
    marks = models.PositiveIntegerField(default=0)
    joined_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"

    


class StudentProfile(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    bio = models.TextField(max_length=100)
    github_url = models.URLField(max_length=200)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return f"Profile of : {self.student.name}"

# from django.db.models import Q, Count, Avg, Max, Min
# from django.utils import timezone
# from students.models import Department, Course, Student

# # 1. Seed Courses & Update/Create Students with Courses & Marks
# cse = Department.objects.get(code="CSE")
# ai = Department.objects.get(code="AI")

# cs301, _ = Course.objects.get_or_create(code="CS301", defaults={"title": "Backend Engineering", "department": cse, "credits": 4})
# ai201, _ = Course.objects.get_or_create(code="AI201", defaults={"title": "Machine Learning", "department": ai, "credits": 4})
# cs101, _ = Course.objects.get_or_create(code="CS101", defaults={"title": "Data Structures", "department": cse, "credits": 3})

# Student.objects.update_or_create(email="arun@gmail.com", defaults={"name": "Arun", "city": "Chennai", "department": cse, "course": cs301, "marks": 92})
# Student.objects.update_or_create(email="kavitha@gmail.com", defaults={"name": "Kavitha", "city": "Madurai", "department": ai, "course": ai201, "marks": 88})
# Student.objects.update_or_create(email="ravi@gmail.com", defaults={"name": "Ravi", "city": "Chennai", "department": ai, "course": ai201, "marks": 76})
# Student.objects.update_or_create(email="divya@gmail.com", defaults={"name": "Divya", "city": "Coimbatore", "department": cse, "course": cs301, "marks": 95})
# Student.objects.update_or_create(email="karthik@gmail.com", defaults={"name": "Karthik", "city": "Chennai", "department": cse, "course": cs101, "marks": 81})

# # --- DAY 08: 8 ORM QUERIES (Lookups, Q Objects, Ordering, Slicing, Projections) ---
# q1 = Student.objects.filter(name__icontains="ar")                                      # 1. Name lookup
# q2 = Student.objects.filter(department__code="CSE")                                   # 2. ForeignKey lookup
# q3 = Student.objects.filter(marks__gte=85)                                            # 3. Marks >= 85
# q4 = Student.objects.filter(joined_at__date=timezone.localdate())                     # 4. Joined today (date lookup)
# q5 = Student.objects.filter(Q(city="Chennai") | Q(marks__gte=90))                     # 5. Q object OR
# q6 = Student.objects.filter(Q(department__code="CSE") & ~Q(city="Coimbatore"))        # 6. Q object AND + NOT
# q7 = Student.objects.order_by("-marks", "name")[:3]                                   # 7. Order + SQL LIMIT 3 slice
# q8_dicts = list(Student.objects.values("name", "marks"))                              # 8a. values() -> list of dicts
# q8_names = list(Student.objects.values_list("name", flat=True))                       # 8b. values_list(flat=True) -> flat list

# print("Top 3:", list(q7))
# print("Names:", q8_names)

# # --- DAY 09: aggregate() vs. annotate() ---
# overall = Student.objects.aggregate(total=Count("id"), avg_marks=Avg("marks"), top_score=Max("marks"))
# print("Overall Summary:", overall)

# course_stats = Course.objects.annotate(student_count=Count("students"), avg_marks=Avg("students__marks"))
# for c in course_stats:
#     print(f"{c.code} ({c.title}) -> Students: {c.student_count}, Avg Marks: {c.avg_marks}")



# from students.models import Student, Skill, StudentProfile

# # 1. Fetch an existing Student instance
# s = Student.objects.first()

# # 2. Create a StudentProfile (forward link) & print bio from Student (reverse access)
# StudentProfile.objects.create(student=s, bio="Backend engineer in training")
# print(s.profile.bio)

# # 3. Create 3 Skill objects & attach all 3 using .add()
# py = Skill.objects.create(name="Python")
# dj = Skill.objects.create(name="Django")
# pg = Skill.objects.create(name="PostgreSQL")
# s.skills.add(py, dj, pg)

# # 4. Print skills from Student (forward) & students from Django skill (reverse)
# print(s.skills.all())
# print(dj.students.all())

# # 5. Combine select_related (1-to-1 / FK) + prefetch_related (M2M) in one query
# students = Student.objects.select_related("department", "profile").prefetch_related("skills").all()
# for st in students:
#     print(st.name, st.department, getattr(st, "profile", None), list(st.skills.all()))

