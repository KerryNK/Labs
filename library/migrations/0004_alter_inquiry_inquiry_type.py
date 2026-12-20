from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('library', '0003_alter_inquiry_inquiry_type'),
    ]

    operations = [
        migrations.AlterField(
            model_name='inquiry',
            name='inquiry_type',
            field=models.CharField(choices=[('launch', 'Product launch updates'), ('demo', 'Demo request'), ('partnership', 'Partnership'), ('media', 'Media / press'), ('career', 'Career interest'), ('general', 'General inquiry')], max_length=30),
        ),
    ]
