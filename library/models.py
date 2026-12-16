from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Book(models.Model):
    name = models.CharField(max_length=20)
    type = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Aouther(models.Model):
    name = models.CharField(max_length=20)
    nationality = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class AoutherBook(models.Model):
    book_name = models.ForeignKey(Book, on_delete=models.CASCADE)
    aouther_name = models.ForeignKey(
        Aouther, on_delete=models.SET_NULL, null=True)
    pages = models.IntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["book_name", "aouther_name", "pages"], name="uniqe constraint 1")
        ]

    def __str__(self):
        return f"{self.book_name} {self.aouther_name}"


class Member(models.Model):
    general_items=[('female','female'),('male','male')]
    general = models.CharField(choices=general_items)
    name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    birthday=models.DateField()

    def __str__(self):
        return f"{self.name} {self.last_name}"


class Customer(models.Model):
    customer = models.ForeignKey(Member, on_delete=models.CASCADE)
    book_name = models.ForeignKey(AoutherBook, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["customer", "book_name", "quantity"], name="uniqe constraint 2")
        ]

    def __str__(self):
        return f"{self.customer} {self.book_name}"


class Manager(models.Model):
    manager = models.ForeignKey(Member, on_delete=models.CASCADE)
    salary = models.DecimalField(max_digits=8, decimal_places=3, validators=[
                                 MinValueValidator(0), MaxValueValidator(1000.0000)])

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["manager", "salary"], name="uniqe constraint 3")
        ]

    def __str__(self):
        return f"{self.manager}"
