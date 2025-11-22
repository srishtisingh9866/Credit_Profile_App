from decimal import Decimal

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('customers', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='creditprofile',
            name='credit_score',
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.AddField(
            model_name='creditprofile',
            name='outstanding_balance',
            field=models.DecimalField(decimal_places=2, default=Decimal('0.00'), max_digits=12),
        ),
        migrations.AddField(
            model_name='creditprofile',
            name='risk_level',
            field=models.CharField(default='Unknown', max_length=20),
        ),
        migrations.AddField(
            model_name='creditprofile',
            name='total_paid',
            field=models.DecimalField(decimal_places=2, default=Decimal('0.00'), max_digits=12),
        ),
    ]

