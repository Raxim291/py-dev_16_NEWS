from django.db import models

# Create your models here.
class news_Category(models.Model):
    category_name=models.CharField(max_length=40)
    def __str__(self):
        return self.category_name

class news_type(models.Model):
    title=models.CharField(max_length=50,verbose_name='maqola nomi')
    Category=models.ForeignKey(news_Category,on_delete=models.CASCADE)
    time=models.DateTimeField(auto_now_add=True)
    image=models.ImageField(upload_to='images/')
    desc=models.TextField()
    def __str__(self):
        return self.title



















































































