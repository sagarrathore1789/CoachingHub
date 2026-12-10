from django.db import models

# Create your models here.

from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Institute(models.Model):
    name = models.CharField(max_length=200)
    logo = models.ImageField(
        upload_to='institute_logos/',
        blank=True,
        null=True
    )
    established_year = models.PositiveIntegerField(
        blank=True,
        null=True
    )
    founder = models.CharField(max_length=150, blank=True)
    description = models.TextField(blank=True)
    website = models.URLField(blank=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='institutes'
    )

    courses = models.ManyToManyField(
        Course,
        through='InstituteCourse',
        related_name='institutes',
        blank=True
    )

    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class InstituteCourse(models.Model):
    institute = models.ForeignKey(
        Institute,
        on_delete=models.CASCADE
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['institute', 'course'],
                name='unique_institute_course'
            )
        ]

    def __str__(self):
        return f"{self.institute.name} - {self.course.name}"


class Branch(models.Model):
    institute = models.ForeignKey(
        Institute,
        on_delete=models.CASCADE,
        related_name='branches'
    )

    branch_name = models.CharField(max_length=200, blank=True)
    state = models.CharField(max_length=100, default='Madhya Pradesh')
    city = models.CharField(max_length=100)
    area = models.CharField(max_length=150, blank=True)
    address = models.TextField(blank=True)
    pincode = models.CharField(max_length=10, blank=True)

    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.institute.name} - {self.city}"


class Contact(models.Model):
    CONTACT_TYPES = [
        ('PHONE', 'Phone'),
        ('EMAIL', 'Email'),
        ('WHATSAPP', 'WhatsApp'),
    ]

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name='contacts'
    )

    contact_type = models.CharField(
        max_length=20,
        choices=CONTACT_TYPES
    )
    value = models.CharField(max_length=200)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.branch} - {self.contact_type}"

class Location(models.Model):
    branch = models.OneToOneField(
        Branch,
        on_delete=models.CASCADE,
        related_name='location'
    )

    latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        blank=True,
        null=True
    )

    longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        blank=True,
        null=True
    )

    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"Location - {self.branch}"

class Contact(models.Model):

    CONTACT_TYPES = [
        ('PHONE', 'Phone'),
        ('EMAIL', 'Email'),
        ('WHATSAPP', 'WhatsApp'),
    ]

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name='contacts'
    )

    contact_type = models.CharField(
        max_length=20,
        choices=CONTACT_TYPES
    )

    value = models.CharField(max_length=200)

    label = models.CharField(
        max_length=100,
        blank=True,
        help_text="Example: Main Office, Admission Enquiry"
    )

    is_primary = models.BooleanField(default=False)

    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.branch} - {self.get_contact_type_display()} - {self.value}"
