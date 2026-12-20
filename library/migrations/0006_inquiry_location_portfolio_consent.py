from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('library', '0005_alter_inquiry_inquiry_type'),
    ]

    operations = [
        migrations.AddField(
            model_name='inquiry',
            name='consent_given',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='inquiry',
            name='location',
            field=models.CharField(blank=True, max_length=160),
        ),
        migrations.AddField(
            model_name='inquiry',
            name='portfolio_url',
            field=models.URLField(blank=True, max_length=500),
        ),
    ]
