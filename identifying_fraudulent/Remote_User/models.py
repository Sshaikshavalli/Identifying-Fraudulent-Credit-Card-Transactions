from django.db import models


class ClientRegister_Model(models.Model):

    username = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=50)
    phoneno = models.CharField(max_length=20)
    country = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)


class detect_fraudulent_cc_transactions(models.Model):
    # max_length kept at 255: 14 columns x 3000 chars exceeds MySQL's 65,535-byte row limit.
    Fid = models.CharField(max_length=255)
    Trans_Date = models.CharField(max_length=255)
    CC_No = models.CharField(max_length=255)
    CC_type = models.CharField(max_length=255)
    Trans_Type = models.CharField(max_length=255)
    Amount = models.CharField(max_length=255)
    Firstname = models.CharField(max_length=255)
    Lastname = models.CharField(max_length=255)
    Gender = models.CharField(max_length=255)
    Age = models.CharField(max_length=255)
    lat = models.CharField(max_length=255)
    lon = models.CharField(max_length=255)
    Transid = models.CharField(max_length=255)
    Prediction = models.CharField(max_length=255)


class detection_ratio(models.Model):

    names = models.CharField(max_length=100)
    ratio = models.CharField(max_length=100)


class detection_accuracy(models.Model):

    names = models.CharField(max_length=100)
    ratio = models.CharField(max_length=100)
