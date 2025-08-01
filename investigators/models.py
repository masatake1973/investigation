from django.db import models

# 調査員が担当できる分野を定義
class FieldOfExpertise(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='担当分野')

    def __str__(self):
        return self.name

# 調査担当エリア   
class Area(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='担当エリア')

    def __str__(self):
        return self.name


# 調査員モデル
class Investigator(models.Model):
    GENDER_CHOICES = [
        ('M', '男性'),
        ('F', '女性'),
        ('O', 'その他'),
    ]

    name = models.CharField(max_length=200, verbose_name='名前')
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name='性別')
    age = models.IntegerField(verbose_name='年齢')
    address = models.CharField(max_length=200, verbose_name='住所')
    phone_number = models.CharField(max_length=20, verbose_name='電話番号')
    email = models.EmailField(unique=True, verbose_name='メールアドレス')
    photo = models.ImageField(upload_to='investigator_photos/', blank=True, null=True, verbose_name='顔写真')
    
    # 多対多の関係を定義
    fields_of_expertise = models.ManyToManyField(FieldOfExpertise, verbose_name='担当できる分野')
    areas = models.ManyToManyField(Area, verbose_name='担当エリア') 
    
    total_assignments = models.IntegerField(default=0, verbose_name='担当調査回数')
    notes = models.TextField(blank=True, verbose_name='備考欄')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

# 調査履歴モデル
class InvestigationHistory(models.Model):
    # 調査員（Investigator）との関連付け
    investigator = models.ForeignKey(Investigator, on_delete=models.CASCADE, related_name='history', verbose_name='調査員')
    assignment_date = models.DateField(verbose_name='担当日')
    client_name = models.CharField(max_length=200, verbose_name='顧客名')
    assignment_details = models.TextField(verbose_name='調査内容')

    def __str__(self):
        return f"{self.investigator.name} - {self.client_name}"