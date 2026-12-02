
from django.db import models


class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=255)
    registration_date = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'customers'
        managed = False

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Account(models.Model):
    account_id = models.AutoField(primary_key=True)
    customer = models.ForeignKey(
        Customer,
        on_delete=models.DO_NOTHING,
        db_column='customer_id',
        related_name='accounts'
    )
    account_number = models.CharField(max_length=20)
    account_type = models.CharField(max_length=20)
    balance = models.DecimalField(max_digits=15, decimal_places=2)
    account_status = models.CharField(max_length=20)
    opening_date = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'accounts'
        managed = False

    def __str__(self):
        return self.account_number


class Transaction(models.Model):
    transaction_id = models.BigAutoField(primary_key=True)

    source_account = models.ForeignKey(
        Account,
        on_delete=models.DO_NOTHING,
        db_column='source_account_id',
        null=True,
        blank=True,
        related_name='outgoing_transactions'
    )

    destination_account = models.ForeignKey(
        Account,
        on_delete=models.DO_NOTHING,
        db_column='destination_account_id',
        null=True,
        blank=True,
        related_name='incoming_transactions'
    )

    transaction_type = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    transaction_date = models.DateTimeField(null=True, blank=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    transaction_status = models.CharField(max_length=20)

    class Meta:
        db_table = 'transactions'
        managed = False

    def __str__(self):
        return f"{self.transaction_type} - {self.amount}"
