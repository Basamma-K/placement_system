from django.db import models


class Job(models.Model):

    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    package = models.CharField(max_length=50)
    eligibility = models.CharField(max_length=50)

    def __str__(self):
        return self.company



class Application(models.Model):

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    fullname = models.CharField(
        max_length=100
    )

    email = models.EmailField()

    cgpa = models.CharField(
        max_length=10
    )

    skills = models.TextField()


    def __str__(self):
        return self.fullname