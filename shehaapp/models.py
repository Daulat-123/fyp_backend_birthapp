from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils.translation import gettext_lazy as _


# ===========================
# Choice Enums
# ===========================
class Roles(models.TextChoices):
    ADMIN = 'admin', _('Administrator')
    SHEHA = 'sheha', _('Sheha')
    USER = 'user', _('User')


class Nationality(models.TextChoices):
    ZANZIBARI = 'Zanzibari', _('Tanzanian')
    TANZANIAN = 'Tanzanian', _('Tanzanian (Non-Zanzibari)')
    FOREIGNER = 'Foreigner', _('Foreigner')


class MaritalStatus(models.TextChoices):
    SINGLE = 'Single', _('Single')
    MARRIED = 'Married', _('Married')
    DIVORCED = 'Divorced', _('Divorced')


class Gender(models.TextChoices):
    MALE = 'Male', _('Male')
    FEMALE = 'Female', _('Female')


class BirthType(models.TextChoices):
    SINGLE = 'Single', _('Single')
    TWINS = 'Twins', _('Twins')
    MORE_THAN_TWO = 'More than two', _('More than two')


class BirthStatus(models.TextChoices):
    ALIVE = 'Alive', _('Alive')
    DEAD = 'Dead', _('Dead')


class Relation(models.TextChoices):
    PARENT = 'Parent', _('Parent')
    LOCAL_MIDWIFE = 'Local midwife', _('Local midwife')
    OFFICIAL_MIDWIFE = 'Official midwife', _('Official midwife')
    OTHER = 'Other', _('Other')


# ===========================
# Abstract Base
# ===========================
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


# ===========================
# User Manager
# ===========================
class UserManager(BaseUserManager):
    def create_user(self, username, email=None, password=None, **extra_fields):
        if not username:
            raise ValueError('The Username must be set')
        if email:
            email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', Roles.ADMIN)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(username, email, password, **extra_fields)


# ===========================
# Core Models
# ===========================
class User(AbstractUser, TimeStampedModel):
    house_number = models.IntegerField(null=True, blank=True)  # Removed unique
    email = models.EmailField(unique=True, null=True, blank=True)
    phone = models.CharField(max_length=20, unique=True, null=True, blank=True)
    role = models.CharField(max_length=10, choices=Roles.choices, default=Roles.USER)

    objects = UserManager()

    def __str__(self):
        return self.username

    def save(self, *args, **kwargs):
        if self.password and not self.password.startswith('pbkdf2_sha256$'):
            self.set_password(self.password)
        super().save(*args, **kwargs)


class Region(TimeStampedModel):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class District(TimeStampedModel):
    name = models.CharField(max_length=100)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='districts')

    def __str__(self):
        return self.name


class Ward(TimeStampedModel):
    name = models.CharField(max_length=100)
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='wards')

    def __str__(self):
        return f"{self.name} - {self.district.name}"


class Sheha(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shehas', limit_choices_to={'role': Roles.SHEHA})
    ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='shehas')

    def __str__(self):
        return self.user.username


# ===========================
# Parent Models
# ===========================
class Mother(TimeStampedModel):
    first_name = models.CharField(max_length=20)
    middle_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    nationality = models.CharField(max_length=20, choices=Nationality.choices)
    occupation = models.CharField(max_length=25)
    place_of_birth_ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='moms_birth_ward')
    place_of_birth_district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='moms_birth_district')
    place_of_residence_ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='moms_residence_ward')
    place_of_residence_district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='moms_residence_district')
    age = models.IntegerField()
    marital_status = models.CharField(max_length=10, choices=MaritalStatus.choices)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Father(TimeStampedModel):
    first_name = models.CharField(max_length=20)
    middle_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    nationality = models.CharField(max_length=20, choices=Nationality.choices)
    occupation = models.CharField(max_length=25)
    place_of_birth_ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='fathers_birth_ward')
    place_of_birth_district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='fathers_birth_district')
    place_of_residence_ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='fathers_residence_ward')
    place_of_residence_district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='fathers_residence_district')
    age = models.IntegerField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# ===========================
# Child & Birth Report
# ===========================
class Child(TimeStampedModel):
    first_name = models.CharField(max_length=20)
    middle_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    gender = models.CharField(max_length=6, choices=Gender.choices)
    birth_type = models.CharField(max_length=50, choices=BirthType.choices)
    birth_status = models.CharField(max_length=10, choices=BirthStatus.choices)
    place_of_birth_ward = models.ForeignKey(Ward, on_delete=models.CASCADE, related_name='child_birth_ward')
    place_of_birth_district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='child_birth_district')
    date_of_birth = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class BirthReport(TimeStampedModel):
    child = models.OneToOneField(Child, on_delete=models.CASCADE, related_name='birth_report')
    mother = models.ForeignKey(Mother, on_delete=models.CASCADE, related_name='birth_reports')
    father = models.ForeignKey(Father, on_delete=models.CASCADE, related_name='birth_reports')
    reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='birth_reports')
    reporter_relation = models.CharField(max_length=50, choices=Relation.choices)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.child.first_name} {self.child.last_name}"
