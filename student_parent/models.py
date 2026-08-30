from django.db import models
from django.db import models

class Student(models.Model):
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)
    standard_id = models.IntegerField(null=True)
    roll_no = models.IntegerField(null=True)
    gender = models.CharField(max_length=255)
    dob = models.DateField()
    doj = models.DateField()
    address = models.CharField(max_length=255)
    height = models.CharField(max_length=255)
    creator_id = models.IntegerField(null=True)
    last_user_id = models.IntegerField(null=True)
    is_active = models.IntegerField(null=True)
    session = models.CharField(max_length=255)
    # photo_location = models.CharField(max_length=255)
    profile_photo = models.ImageField(upload_to='student_parent/static', null = True)

    def _str_(self):
        return f"{self.firstname} {self.lastname} {self.standard_id} {self.roll_no}  {self.gender} {self.dob} {self.doj} {self.address} {self.height} {self.last_user_id} {self.is_activate} {self.session} {self.profile_photo}"

class Parent(models.Model):
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)
    dob = models.DateField()
    gender = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    creator_id = models.IntegerField(null=True)
    last_user_id = models.IntegerField(null=True)

    