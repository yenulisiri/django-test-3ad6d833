from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Category, Task, Note, PaymentDetails, Timer, Configuration
from django.core.exceptions import ValidationError

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

    def validate_name(self, value):
        if not value:
            raise serializers.ValidationError("Category name cannot be empty.")
        return value

class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = '__all__'

class PaymentDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentDetails
        fields = '__all__'

class TimerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Timer
        fields = '__all__'

class TaskSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        allow_null=True
    )
    paymentDetails = PaymentDetailsSerializer(read_only=True)
    paymentDetails_id = serializers.PrimaryKeyRelatedField(
        queryset=PaymentDetails.objects.all(),
        source='paymentDetails',
        write_only=True,
        allow_null=True,
        required=False
    )
    timer = TimerSerializer(read_only=True)
    timer_id = serializers.PrimaryKeyRelatedField(
        queryset=Timer.objects.all(),
        source='timer',
        write_only=True,
        allow_null=True,
        required=False
    )
    notes = NoteSerializer(many=True, read_only=True)
    notes_ids = serializers.PrimaryKeyRelatedField(
        queryset=Note.objects.all(),
        many=True,
        source='notes',
        write_only=True,
        allow_empty=True,
        required=False
    )
    parent_task = serializers.PrimaryKeyRelatedField(
        queryset=Task.objects.all(),
        allow_null=True,
        required=False
    )
    subtasks = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = '__all__'

    def get_subtasks(self, obj):
        subtasks = Task.objects.filter(parent_task=obj)
        serializer = TaskSerializer(subtasks, many=True)
        return serializer.data

    def validate_name(self, value):
        if not value:
            raise serializers.ValidationError("Task name cannot be empty.")
        return value

    def validate(self, data):
        if self.instance is None:  # Creating a new task
            if not data.get('category') and not data.get('parent_task'):
                raise serializers.ValidationError("A new task must have a category or a parent task.")
            if data.get('category') and data.get('parent_task'):
                raise serializers.ValidationError("Task cannot have a parent task AND a category.")
        return data

    def create(self, validated_data):
        notes = validated_data.pop('notes', [])
        payment_details = validated_data.pop('paymentDetails', None)
        timer_data = validated_data.pop('timer', None)

        if timer_data:
            timer = Timer.objects.create(**timer_data)
            validated_data['timer'] = timer
        if payment_details:
            payment = PaymentDetails.objects.create(**payment_details)
            validated_data['paymentDetails'] = payment

        task = Task.objects.create(**validated_data)
        task.notes.set(notes)
        return task

    def update(self, instance, validated_data):
        notes = validated_data.pop('notes', instance.notes.all())
        payment_details_data = validated_data.pop('paymentDetails', None)
        timer_data = validated_data.pop('timer', None)

        if timer_data:
            timer_serializer = TimerSerializer(instance=instance.timer, data=timer_data, partial=True)
            if timer_serializer.is_valid(raise_exception=True):
                instance.timer = timer_serializer.save()
        if payment_details_data:
             payment_details_serializer = PaymentDetailsSerializer(instance=instance.paymentDetails, data=payment_details_data, partial=True)
             if payment_details_serializer.is_valid(raise_exception=True):
                instance.paymentDetails = payment_details_serializer.save()

        instance.name = validated_data.get('name', instance.name)
        instance.color = validated_data.get('color', instance.color)
        instance.description = validated_data.get('description', instance.description)
        instance.priority = validated_data.get('priority', instance.priority)
        instance.dueDate = validated_data.get('dueDate', instance.dueDate)
        instance.isCompleted = validated_data.get('isCompleted', instance.isCompleted)
        instance.category = validated_data.get('category', instance.category)
        instance.parent_task = validated_data.get('parent_task', instance.parent_task)
        instance.save()

        instance.notes.set(notes)
        return instance

class ConfigurationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Configuration
        fields = '__all__'