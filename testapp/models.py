from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=200)
    color = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.name

class PaymentDetails(models.Model):
    paymentPerHour = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    paymentForCompletion = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    isPaid = models.BooleanField(default=False)
    terms = models.TextField(blank=True, null=True)
    paymentNote = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Payment Details (Paid: {self.isPaid})"

class Timer(models.Model):
    currentTime = models.DurationField(default='00:00:00')

    def __str__(self):
        return str(self.currentTime)

class Note(models.Model):
    content = models.TextField()

    def __str__(self):
        return self.content

class Task(models.Model):
    name = models.CharField(max_length=200)
    color = models.CharField(max_length=50, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    priority = models.CharField(max_length=50, blank=True, null=True)
    dueDate = models.DateField(blank=True, null=True)
    isCompleted = models.BooleanField(default=False)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    parent_task = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='subtasks')
    timer = models.OneToOneField(Timer, on_delete=models.CASCADE, blank=True, null=True, related_name='task')
    paymentDetails = models.OneToOneField(PaymentDetails, on_delete=models.CASCADE, blank=True, null=True, related_name='task')
    notes = models.ManyToManyField(Note, blank=True, related_name='tasks')
    creation_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Configuration(models.Model):
    menuAppearance = models.CharField(max_length=100, default='default')
    toolbarAppearance = models.CharField(max_length=100, default='default')
    categoryBarAppearance = models.CharField(max_length=100, default='default')
    language = models.CharField(max_length=50, default='en')
    currency = models.CharField(max_length=10, default='$')
    programCloseBehavior = models.CharField(max_length=100, default='minimize')
    backupOnTerminate = models.BooleanField(default=False)

    def __str__(self):
        return "Configuration"