from django.db import models

# Create your models here.

class Pregnancy(models.Model):
    id = models.UUIDField(primary_key=True)
    user_id = models.UUIDField()
    nickname = models.CharField(max_length=150, blank=True, null=True)
    lmp_date = models.DateField(blank=True, null=True)
    edd_date = models.DateField(blank=True, null=True)
    pregnancy_type = models.CharField(max_length=30, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = "pregnancies"
        managed = False


class Exam(models.Model):
    id = models.UUIDField(primary_key=True)
    pregnancy_id = models.UUIDField()
    exam_type = models.CharField(max_length=50)
    title = models.CharField(max_length=200)
    exam_date = models.DateField()
    summary = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = "exams"
        managed = False


class DiaryEntry(models.Model):
    id = models.UUIDField(primary_key=True)
    pregnancy_id = models.UUIDField()
    entry_date = models.DateField()
    mood = models.CharField(max_length=20, blank=True, null=True)
    title = models.CharField(max_length=200, blank=True, null=True)
    content = models.TextField()
    tags = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = "diary_entries"
        managed = False


class MediaFile(models.Model):
    id = models.UUIDField(primary_key=True)
    pregnancy_id = models.UUIDField()
    file_url = models.TextField()
    media_type = models.CharField(max_length=20)
    taken_at = models.DateTimeField(blank=True, null=True)
    gestational_week = models.IntegerField(blank=True, null=True)
    is_belly_photo = models.BooleanField(default=False)
    is_ultrasound = models.BooleanField(default=False)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        db_table = "media_files"
        managed = False


class Contact(models.Model):
    id = models.UUIDField(primary_key=True)
    user_id = models.UUIDField()
    contact_type = models.CharField(max_length=30)
    name = models.CharField(max_length=150)
    role_or_relationship = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    whatsapp = models.CharField(max_length=30, blank=True, null=True)
    email = models.CharField(max_length=150, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    is_favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = "contacts"
        managed = False


class Article(models.Model):
    id = models.UUIDField(primary_key=True)
    title = models.CharField(max_length=200)
    slug = models.CharField(max_length=200, blank=True, null=True)
    content = models.TextField()
    gestational_week_min = models.IntegerField(blank=True, null=True)
    gestational_week_max = models.IntegerField(blank=True, null=True)
    category = models.CharField(max_length=50, blank=True, null=True)
    source = models.CharField(max_length=200, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = "articles"
        managed = False
