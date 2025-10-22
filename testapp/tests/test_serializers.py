from django.test import TestCase
from rest_framework.exceptions import ValidationError
from testapp.models import Category, Task, Note, PaymentDetails, Timer, Configuration
from testapp.serializers import CategorySerializer, TaskSerializer, NoteSerializer, PaymentDetailsSerializer, TimerSerializer, ConfigurationSerializer
from django.contrib.auth.models import User
import datetime

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_category_serializer_valid_data(self):
        data = {'name': 'Test Category'}
        serializer = CategorySerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_category_serializer_invalid_data(self):
        data = {'name': ''}
        serializer = CategorySerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)

    def test_task_serializer_valid_data(self):
        category = Category.objects.create(name="Test Category")
        payment_details = PaymentDetails.objects.create(paymentPerHour=10.00)
        timer = Timer.objects.create(currentTime=datetime.timedelta(hours=1))
        data = {'name': 'Test Task', 'category': category.pk, 'paymentDetails': payment_details.pk, 'timer': timer.pk}
        serializer = TaskSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_task_serializer_invalid_data(self):
        data = {'name': ''}
        serializer = TaskSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)

    def test_task_serializer_create_with_valid_data(self):
        category = Category.objects.create(name="Test Category")
        data = {'name': 'Test Task', 'category': category.pk}
        serializer = TaskSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        task = serializer.save()
        self.assertEqual(task.name, 'Test Task')
        self.assertEqual(task.category, category)

    def test_configuration_serializer_valid_data(self):
        data = {'menuAppearance': 'dark', 'language': 'es'}
        serializer = ConfigurationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_configuration_serializer_create(self):
        data = {'menuAppearance': 'dark', 'language': 'es'}
        serializer = ConfigurationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        config = serializer.save()
        self.assertEqual(config.menuAppearance, 'dark')
        self.assertEqual(config.language, 'es')