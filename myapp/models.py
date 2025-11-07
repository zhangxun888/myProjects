from django.db import models
import mongoengine


class zhilian(mongoengine.Document):

    jobType = mongoengine.StringField()
    jobName = mongoengine.StringField()
    emplType = mongoengine.StringField()
    eduLevel = mongoengine.StringField()
    companyName = mongoengine.StringField()
    salary = mongoengine.ListField()
    welfare = mongoengine.ListField()
    city = mongoengine.StringField()
    workingExp = mongoengine.ListField()
    infoComLink = mongoengine.StringField()
    positionUrl = mongoengine.StringField()
    extractSkillTag = mongoengine.ListField()
    releaseTime=mongoengine.StringField()


class MySQLJob(models.Model):
    """
    MySQL数据库职位数据模型
    """
    jobType = models.CharField(max_length=255)
    jobName = models.CharField(max_length=255)
    emplType = models.CharField(max_length=255)
    eduLevel = models.CharField(max_length=255)
    companyName = models.CharField(max_length=255)
    salary = models.CharField(max_length=255)  # 将列表转换为字符串存储
    welfare = models.TextField()  # 将列表转换为字符串存储
    city = models.CharField(max_length=255)
    workingExp = models.CharField(max_length=255)  # 将列表转换为字符串存储
    infoComLink = models.URLField(max_length=500)
    positionUrl = models.URLField(max_length=500)
    extractSkillTag = models.TextField()  # 将列表转换为字符串存储
    releaseTime = models.CharField(max_length=255)

    class Meta:
        db_table = 'job_data'
