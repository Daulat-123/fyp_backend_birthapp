from rest_framework import serializers
from .models import (
    User, Region, District, Ward, Sheha,
    Child, Mother, Father, BirthReport
)
from datetime import timezone

# Base serializer for timestamp fields
class TimeStampedSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    class Meta:
        abstract = True

# User serializer
class UserSerializer(TimeStampedSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = '__all__'  # or list explicitly, just don't exclude password
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User.objects.create_user(password=password, **validated_data)
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance





class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role', 'house_number')


class ShehaSerializer(TimeStampedSerializer):
    user = serializers.SlugRelatedField(
        queryset=User.objects.all(),
        slug_field='username'
    )
    ward = serializers.SlugRelatedField(
        queryset=Ward.objects.all(),
        slug_field='name'
    )

    class Meta:
        model = Sheha
        fields = ['id', 'user', 'ward', 'created_at', 'updated_at']


from rest_framework import serializers
from .models import Ward, District, Father, Region

# ===========================
# Region Serializer
# ===========================
class RegionSerializer(TimeStampedSerializer):
    class Meta:
        model = Region
        fields = ['id', 'name']

# ===========================
# District Serializer
# ===========================
class DistrictSerializer(TimeStampedSerializer):
    region = RegionSerializer(read_only=True)
    region_id = serializers.PrimaryKeyRelatedField(
        queryset=Region.objects.all(),
        source='region',
        write_only=True
    )

    class Meta:
        model = District
        fields = ['id', 'name', 'region', 'region_id']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['region'] = instance.region.name
        return representation

# ===========================
# Ward Serializer
# ===========================
class WardSerializer(TimeStampedSerializer):
    district = DistrictSerializer(read_only=True)
    district_id = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(),
        source='district',
        write_only=True
    )

    class Meta:
        model = Ward
        fields = ['id', 'name', 'district', 'district_id']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['district'] = instance.district.name
        # Include region name in the representation for convenience
        representation['region'] = instance.district.region.name
        representation['region_id'] = instance.district.region.id
        return representation

# ===========================
# Father Serializer
# ===========================
class FatherSerializer(TimeStampedSerializer):
    place_of_birth_ward = WardSerializer(read_only=True)
    place_of_residence_ward = WardSerializer(read_only=True)
    place_of_birth_ward_id = serializers.PrimaryKeyRelatedField(
        queryset=Ward.objects.all(),
        source='place_of_birth_ward',
        write_only=True
    )
    place_of_residence_ward_id = serializers.PrimaryKeyRelatedField(
        queryset=Ward.objects.all(),
        source='place_of_residence_ward',
        write_only=True
    )
    place_of_birth_district = DistrictSerializer(read_only=True)
    place_of_residence_district = DistrictSerializer(read_only=True)
    place_of_birth_district_id = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(),
        source='place_of_birth_district',
        write_only=True
    )
    place_of_residence_district_id = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(),
        source='place_of_residence_district',
        write_only=True
    )
    nationality_display = serializers.CharField(source='get_nationality_display', read_only=True)

    class Meta:
        model = Father
        fields = [
            'id',
            'first_name',
            'middle_name',
            'last_name',
            'nationality',
            'nationality_display',
            'occupation',
            'place_of_birth_ward',
            'place_of_birth_ward_id',
            'place_of_birth_district',
            'place_of_birth_district_id',
            'place_of_residence_ward',
            'place_of_residence_ward_id',
            'place_of_residence_district',
            'place_of_residence_district_id',
            'age',

        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        # Simplify the nested representations
        representation['place_of_birth_ward'] = instance.place_of_birth_ward.name
        representation['place_of_residence_ward'] = instance.place_of_residence_ward.name
        representation['place_of_birth_district'] = instance.place_of_birth_district.name
        representation['place_of_residence_district'] = instance.place_of_residence_district.name
        return representation



class MotherSerializer(TimeStampedSerializer):
    place_of_birth_ward = WardSerializer(read_only=True)
    place_of_residence_ward = WardSerializer(read_only=True)
    place_of_birth_ward_id = serializers.PrimaryKeyRelatedField(
        queryset=Ward.objects.all(),
        source='place_of_birth_ward',
        write_only=True
    )
    place_of_residence_ward_id = serializers.PrimaryKeyRelatedField(
        queryset=Ward.objects.all(),
        source='place_of_residence_ward',
        write_only=True
    )
    place_of_birth_district = DistrictSerializer(read_only=True)
    place_of_residence_district = DistrictSerializer(read_only=True)
    place_of_birth_district_id = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(),
        source='place_of_birth_district',
        write_only=True
    )
    place_of_residence_district_id = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(),
        source='place_of_residence_district',
        write_only=True
    )
    nationality_display = serializers.CharField(source='get_nationality_display', read_only=True)
    marital_status_display = serializers.CharField(source='get_marital_status_display', read_only=True)

    class Meta:
        model = Mother
        fields = [
            'id',
            'first_name',
            'middle_name',
            'last_name',
            'nationality',
            'nationality_display',
            'occupation',
            'place_of_birth_ward',
            'place_of_birth_ward_id',
            'place_of_birth_district',
            'place_of_birth_district_id',
            'place_of_residence_ward',
            'place_of_residence_ward_id',
            'place_of_residence_district',
            'place_of_residence_district_id',
            'marital_status',
            'marital_status_display',
            'age',

        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        # Simplify the nested representations
        representation['place_of_birth_ward'] = instance.place_of_birth_ward.name
        representation['place_of_residence_ward'] = instance.place_of_residence_ward.name
        representation['place_of_birth_district'] = instance.place_of_birth_district.name
        representation['place_of_residence_district'] = instance.place_of_residence_district.name
        return representation


# # Child serializer
# class ChildSerializer(TimeStampedSerializer):
#     place_of_birth_ward = serializers.SlugRelatedField(queryset=Ward.objects.all(), slug_field='name')
#     place_of_birth_district = serializers.SlugRelatedField(queryset=District.objects.all(), slug_field='name')

#     class Meta:
#         model = Child
#         fields = '__all__'

class ChildSerializer(TimeStampedSerializer):
    place_of_birth_ward = serializers.StringRelatedField(read_only=True)
    place_of_birth_district = serializers.StringRelatedField(read_only=True)
    place_of_birth_ward_id = serializers.PrimaryKeyRelatedField(
        queryset=Ward.objects.all(),
        source='place_of_birth_ward',
        write_only=True
    )
    place_of_birth_district_id = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(),
        source='place_of_birth_district',
        write_only=True
    )
    gender_display = serializers.CharField(source='get_gender_display', read_only=True)
    birth_type_display = serializers.CharField(source='get_birth_type_display', read_only=True)
    birth_status_display = serializers.CharField(source='get_birth_status_display', read_only=True)

    class Meta:
        model = Child
        fields = [
            'id',
            'first_name',
            'middle_name',
            'last_name',
            'gender',
            'gender_display',
            'birth_type',
            'birth_type_display',
            'birth_status',
            'birth_status_display',
            'place_of_birth_ward',
            'place_of_birth_ward_id',
            'place_of_birth_district',
            'place_of_birth_district_id',
            'date_of_birth',
            'created_at',
            'updated_at'
        ]
        extra_kwargs = {
            'date_of_birth': {'required': True}
        }

    # def validate_date_of_birth(self, value):
    #     if value > timezone.now().date():
    #         raise serializers.ValidationError("Date of birth cannot be in the future")
    #     return value



from rest_framework import serializers
from .models import BirthReport, User
from django.utils.translation import gettext_lazy as _

class BirthReportSerializer(TimeStampedSerializer):
    child_details = serializers.SerializerMethodField()
    mother_details = serializers.SerializerMethodField()
    father_details = serializers.SerializerMethodField()
    reporter_details = serializers.SerializerMethodField()
    reporter_relation_display = serializers.CharField(source='get_reporter_relation_display', read_only=True)

    class Meta:
        model = BirthReport
        fields = [
            'id',
            'child',
            'child_details',
            'mother',
            'mother_details',
            'father',
            'father_details',
            'reporter',
            'reporter_details',
            'reporter_relation',
            'reporter_relation_display',
            'date',
            'created_at',
            'updated_at'
        ]
        extra_kwargs = {
            'child': {'write_only': True},
            'mother': {'write_only': True},
            'father': {'write_only': True},
            'reporter': {'write_only': True},
        }

    def get_child_details(self, obj):
        return {
            'name': f"{obj.child.first_name} {obj.child.middle_name} {obj.child.last_name}",
            'gender': obj.child.get_gender_display(),
            'birth_type': obj.child.get_birth_type_display(),
            'birth_status': obj.child.get_birth_status_display(),
            'date_of_birth': obj.child.date_of_birth,
            'birth_place': f"{obj.child.place_of_birth_ward.name}, {obj.child.place_of_birth_district.name}"
        }

    def get_mother_details(self, obj):
        return {
            'name': f"{obj.mother.first_name} {obj.mother.middle_name} {obj.mother.last_name}",
            'nationality': obj.mother.get_nationality_display(),
            'marital_status': obj.mother.get_marital_status_display(),
            'age': obj.mother.age,
            'occupation': obj.mother.occupation,
            'birth_place': f"{obj.mother.place_of_birth_ward.name}, {obj.mother.place_of_birth_district.name}",
            'residence': f"{obj.mother.place_of_residence_ward.name}, {obj.mother.place_of_residence_district.name}"
        }

    def get_father_details(self, obj):
        return {
            'name': f"{obj.father.first_name} {obj.father.middle_name} {obj.father.last_name}",
            'nationality': obj.father.get_nationality_display(),
            'age': obj.father.age,
            'occupation': obj.father.occupation,
            'birth_place': f"{obj.father.place_of_birth_ward.name}, {obj.father.place_of_birth_district.name}",
            'residence': f"{obj.father.place_of_residence_ward.name}, {obj.father.place_of_residence_district.name}"
        }

    def get_reporter_details(self, obj):
        return {
            'name': obj.reporter.get_full_name() or obj.reporter.username,
            'role': obj.reporter.get_role_display()
        }

# # BirthReport serializer with nested read + slug write
# class BirthReportSerializer(TimeStampedSerializer):
#     child = ChildSerializer(read_only=True)
#     mother = MotherSerializer(read_only=True)
#     father = FatherSerializer(read_only=True)
#     reporter = UserSerializer(read_only=True)

#     # For writes, accept slugs (first_name for child/mother/father, username for reporter)
#     child_id = serializers.SlugRelatedField(
#         slug_field='first_name',
#         queryset=Child.objects.all(),
#         write_only=True
#     )
#     mother_id = serializers.SlugRelatedField(
#         slug_field='first_name',
#         queryset=Mother.objects.all(),
#         write_only=True
#     )
#     father_id = serializers.SlugRelatedField(
#         slug_field='first_name',
#         queryset=Father.objects.all(),
#         write_only=True
#     )
#     reporter_id = serializers.SlugRelatedField(
#         slug_field='username',
#         queryset=User.objects.all(),
#         write_only=True
#     )

#     reporter_relation = serializers.ChoiceField(choices=BirthReport._meta.get_field('reporter_relation').choices)
#     date = serializers.DateField(read_only=True)

#     class Meta:
#         model = BirthReport
#         fields = [
#             'id',
#             'child', 'child_id',
#             'mother', 'mother_id',
#             'father', 'father_id',
#             'reporter', 'reporter_id',
#             'reporter_relation',
#             'date',
#             'created_at',
#             'updated_at',
#         ]

#     def create(self, validated_data):
#         # Pop write_only slugs
#         child = validated_data.pop('child_id')
#         mother = validated_data.pop('mother_id')
#         father = validated_data.pop('father_id')
#         reporter = validated_data.pop('reporter_id')

#         birth_report = BirthReport.objects.create(
#             child=child,
#             mother=mother,
#             father=father,
#             reporter=reporter,
#             **validated_data
#         )
#         return birth_report

#     def update(self, instance, validated_data):
#         # Similar logic for update, if needed
#         child = validated_data.pop('child_id', None)
#         mother = validated_data.pop('mother_id', None)
#         father = validated_data.pop('father_id', None)
#         reporter = validated_data.pop('reporter_id', None)

#         if child:
#             instance.child = child
#         if mother:
#             instance.mother = mother
#         if father:
#             instance.father = father
#         if reporter:
#             instance.reporter = reporter

#         for attr, value in validated_data.items():
#             setattr(instance, attr, value)
#         instance.save()
#         return instance
