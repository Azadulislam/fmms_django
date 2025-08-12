from django.db import migrations, models
import django.db.models.deletion
import uuid

def create_initial_data(apps, schema_editor):
    StatusType = apps.get_model('status', 'StatusType')
    Status = apps.get_model('status', 'Status')

    # Create Status Types
    payment_type = StatusType.objects.create(
        name='payment',
        description='Payment related statuses'
    )
    expense_type = StatusType.objects.create(
        name='expense',
        description='Expense related statuses'
    )
    active_type = StatusType.objects.create(
        name='active',
        description='Active/Inactive statuses'
    )

    # Create Statuses
    statuses = [
        # Payment Statuses
        {'title': 'Due', 'type': payment_type, 'description': 'Payment is due'},
        {'title': 'Paid', 'type': payment_type, 'description': 'Payment has been made'},
        
        # Expense Statuses
        {'title': 'Done', 'type': expense_type, 'description': 'Expense has been completed'},
        {'title': 'Pending', 'type': expense_type, 'description': 'Expense is pending'},
        {'title': 'Hold', 'type': expense_type, 'description': 'Expense is on hold'},
        
        # Active Statuses
        {'title': 'Active', 'type': active_type, 'description': 'Item is active'},
        {'title': 'Inactive', 'type': active_type, 'description': 'Item is inactive'},
    ]

    for status_data in statuses:
        Status.objects.create(
            uid=str(uuid.uuid4()),
            **status_data
        )

def reverse_initial_data(apps, schema_editor):
    Status = apps.get_model('status', 'Status')
    StatusType = apps.get_model('status', 'StatusType')
    
    Status.objects.all().delete()
    StatusType.objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [
        ('status', '0001_initial'),
    ]

    operations = [
        # Create StatusType model
        migrations.CreateModel(
            name='StatusType',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=50, unique=True)),
                ('description', models.TextField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        # Add type field to Status model
        migrations.AddField(
            model_name='status',
            name='type',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='statuses', to='status.statustype'),
        ),
        # Update Status model options
        migrations.AlterModelOptions(
            name='status',
            options={'ordering': ['type', 'title']},
        ),
        # Add unique constraint
        migrations.AddConstraint(
            model_name='status',
            constraint=models.UniqueConstraint(fields=('title', 'type'), name='unique_status_title_type'),
        ),
        # Populate initial data
        migrations.RunPython(create_initial_data, reverse_initial_data),
        # Make type field required
        migrations.AlterField(
            model_name='status',
            name='type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='statuses', to='status.statustype'),
        ),
    ] 