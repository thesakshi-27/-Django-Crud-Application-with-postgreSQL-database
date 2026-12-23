from django.db import models

# Create your models here.
class Tbl_student(models.Model):
    id=models.AutoField(primary_key=True)
    email=models.EmailField( null=False)
    password=models.CharField( max_length=20, null=False)


class Meta:
    db_table= 'tbl_student'
    