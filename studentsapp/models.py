from django.db import models
from django.urls import reverse

class Parent(models.Model):
    MOTHER = 'M'
    FATHER = 'F'
    GUARDIAN = 'G'
    PARENT_TYPE_CHOICES = [
        (MOTHER, 'Mother'),
        (FATHER, 'Father'),
        (GUARDIAN, 'Guardian'),
    ]
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    parent_type = models.CharField(
        max_length=1,
        choices=PARENT_TYPE_CHOICES,
        default=MOTHER,
    )
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    photo = models.ImageField(upload_to='parents/', blank=True, null=True)
    
    class Meta:
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.get_parent_type_display()}: {self.first_name} {self.last_name}"
    
    def get_absolute_url(self):
        return reverse('student_list')


class Student(models.Model):
    FRESHMAN = 'FR'
    SOPHOMORE = 'SO'
    JUNIOR = 'JR'
    SENIOR = 'SR'
    YEAR_IN_SCHOOL_CHOICES = [
        (FRESHMAN, 'Freshman'),
        (SOPHOMORE, 'Sophomore'),
        (JUNIOR, 'Junior'),
        (SENIOR, 'Senior'),
    ]

    # Personal info
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    year_of_entry = models.PositiveIntegerField()
    year_in_school = models.CharField(
        max_length=2,
        choices=YEAR_IN_SCHOOL_CHOICES,
        default=FRESHMAN,
    )

    # School info
    current_class = models.CharField(
        max_length=2,
        choices=[
            ('S1','S1'),
            ('S2','S2'),
            ('S3','S3'),
            ('S4','S4'),
            ('S5','S5'),
            ('S6','S6'),
        ],
        default='S1',
    )

    STREAM_CHOICES_S1_S4 = [
        ('blue','Blue'),
        ('green','Green'),
        ('yellow','Yellow'),
        ('red','Red'),
        ('orange','Orange'),
    ]
    STREAM_CHOICES_S5_S6 = [
        ('blue','Blue'),
        ('orange','Orange'),
        ('red','Red'),
    ]

    # ⚡ Fix: include all possible stream choices
    stream = models.CharField(
        max_length=10,
        choices=STREAM_CHOICES_S1_S4 + STREAM_CHOICES_S5_S6,
        blank=True,
        null=True,
    )

    pay_code = models.CharField(max_length=20, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=10)
    mother = models.ForeignKey(
        Parent, on_delete=models.SET_NULL, null=True, blank=True, related_name='children_as_mother'
    )
    father = models.ForeignKey(
        Parent, on_delete=models.SET_NULL, null=True, blank=True, related_name='children_as_father'
    )
    guardians = models.ManyToManyField(
        Parent, blank=True, related_name='children_as_guardian'
    )
    photo = models.ImageField(upload_to='students/', blank=True, null=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
