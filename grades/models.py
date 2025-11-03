from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20)
    english = models.IntegerField()
    math = models.IntegerField()
    science = models.IntegerField()
    social = models.IntegerField()
    computer = models.IntegerField()
    total = models.IntegerField(blank=True, null=True)
    percentage = models.FloatField(blank=True, null=True)
    grade = models.CharField(max_length=2, blank=True, null=True)

    def save(self, *args, **kwargs):
        self.total = self.english + self.math + self.science + self.social + self.computer
        self.percentage = self.total / 5

        if self.percentage >= 90:
            self.grade = 'A+'
        elif self.percentage >= 80:
            self.grade = 'A'
        elif self.percentage >= 70:
            self.grade = 'B'
        elif self.percentage >= 60:
            self.grade = 'C'
        elif self.percentage >= 50:
            self.grade = 'D'
        else:
            self.grade = 'F'

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
