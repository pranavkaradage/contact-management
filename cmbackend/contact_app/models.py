from django.db import models

class Contact(models.Model):

    # Personal Info
    fullName = models.CharField(max_length=200)
    email = models.EmailField()
    mobile = models.CharField(max_length=20)
    altMobile = models.CharField(max_length=20, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=20, blank=True, null=True)
    
    # Professional Info
    jobTitle = models.CharField(max_length=200, blank=True)
    department = models.CharField(max_length=200, blank=True)
    companyName = models.CharField(max_length=200)
    companyWebsite = models.CharField(max_length=300, blank=True)
    workEmail = models.EmailField(blank=True, null=True)
    workPhone = models.CharField(max_length=20, blank=True)

    # Address
    country = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)
    pincode = models.CharField(max_length=10, blank=True)
    address = models.TextField(blank=True)

    # Social Profiles
    linkedin = models.CharField(max_length=300, blank=True)
    twitter = models.CharField(max_length=300, blank=True)
    facebook = models.CharField(max_length=300, blank=True)
    instagram = models.CharField(max_length=300, blank=True)
    github = models.CharField(max_length=300, blank=True)
    portfolio = models.CharField(max_length=300, blank=True)

    # Company Auto Info
    companyLinkedIn = models.CharField(max_length=300, blank=True)
    companyEmail = models.CharField(max_length=200, blank=True)
    companyPhone = models.CharField(max_length=20, blank=True)
    companyAddress = models.TextField(blank=True)
    foundedYear = models.CharField(max_length=10, blank=True)
    industry = models.CharField(max_length=100, blank=True)
    products = models.TextField(blank=True)
    services = models.TextField(blank=True)

    # Notes
    notes = models.TextField(blank=True)

    # Visiting Card Upload
    visitingCard = models.FileField(upload_to="visiting_cards/", blank=True, null=True)

    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.fullName
