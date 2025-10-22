from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Category, Task, Note, PaymentDetails, Timer, Configuration
import datetime

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_category_creation(self):
        category = Category.objects.create(name="Test Category")
        self.assertEqual(str(category), "Test Category")

    def test_paymentdetails_creation(self):
        payment_details = PaymentDetails.objects.create(paymentPerHour=10.00, paymentForCompletion=50.00, isPaid=True)
        self.assertEqual(str(payment_details), "Payment Details (Paid: True)")

    def test_timer_creation(self):
        timer = Timer.objects.create(currentTime=datetime.timedelta(hours=1, minutes=30))
        self.assertEqual(str(timer), "1:30:00")

    def test_note_creation(self):
        note = Note.objects.create(content="Test Note Content")
        self.assertEqual(str(note), "Test Note Content")

    def test_task_creation(self):
        category = Category.objects.create(name="Test Category")
        task = Task.objects.create(name="Test Task", category=category)
        self.assertEqual(str(task), "Test Task")

    def test_configuration_creation(self):
        config = Configuration.objects.create()
        self.assertEqual(str(config), "Configuration")