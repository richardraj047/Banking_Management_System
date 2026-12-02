from django.contrib import messages
from django.db import connection, DatabaseError
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from banking.models import Customer, Account, Transaction

@login_required
def dashboard(request):
    total_customers = Customer.objects.count()
    total_accounts = Account.objects.count()
    total_transactions = Transaction.objects.count()

    total_balance = Account.objects.aggregate(
        total=Sum('balance')
    )['total'] or 0

    recent_transactions = Transaction.objects.select_related(
        'source_account',
        'destination_account'
    ).order_by('-transaction_date', '-transaction_id')[:5]

    context = {
        'total_customers': total_customers,
        'total_accounts': total_accounts,
        'total_transactions': total_transactions,
        'total_balance': total_balance,
        'recent_transactions': recent_transactions,
    }

    return render(request, 'banking/dashboard.html', context)

@login_required
def customer_list(request):
    customers = Customer.objects.all().order_by('customer_id')

    context = {
        'customers': customers,
    }

    return render(request, 'banking/customers.html', context)

@login_required
def account_list(request):
    accounts = Account.objects.select_related(
        'customer'
    ).all().order_by('account_id')

    context = {
        'accounts': accounts,
    }

    return render(request, 'banking/accounts.html', context)

@login_required
def transaction_list(request):
    transactions = Transaction.objects.select_related(
        'source_account',
        'destination_account'
    ).all().order_by(
        '-transaction_date',
        '-transaction_id'
    )

    context = {
        'transactions': transactions,
    }

    return render(request, 'banking/transactions.html', context)

@login_required
def deposit(request):
    if request.method == 'POST':
        account_id = request.POST.get('account_id')
        amount = request.POST.get('amount')

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL deposit_money(%s, %s)",
                    [account_id, amount]
                )

                while cursor.nextset():
                    pass

            messages.success(request, 'Deposit completed successfully!')

        except DatabaseError as e:
            messages.error(request, f'Deposit failed: {e}')

        return redirect('deposit')

    accounts = Account.objects.filter(account_status='Active')

    return render(request, 'banking/deposit.html', {
        'accounts': accounts
    })

@login_required
def withdraw(request):
    if request.method == 'POST':
        account_id = request.POST.get('account_id')
        amount = request.POST.get('amount')

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL withdraw_money(%s, %s)",
                    [account_id, amount]
                )

                while cursor.nextset():
                    pass

            messages.success(request, 'Withdrawal completed successfully!')

        except DatabaseError as e:
            messages.error(request, f'Withdrawal failed: {e}')

        return redirect('withdraw')

    accounts = Account.objects.filter(account_status='Active')

    return render(request, 'banking/withdraw.html', {
        'accounts': accounts
    })


@login_required
def transfer(request):
    if request.method == 'POST':
        source_account = request.POST.get('source_account')
        destination_account = request.POST.get('destination_account')
        amount = request.POST.get('amount')

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL transfer_money(%s, %s, %s)",
                    [source_account, destination_account, amount]
                )

                while cursor.nextset():
                    pass

            messages.success(request, 'Fund transfer completed successfully!')

        except DatabaseError as e:
            messages.error(request, f'Transfer failed: {e}')

        return redirect('transfer')

    accounts = Account.objects.filter(account_status='Active')

    return render(request, 'banking/transfer.html', {
        'accounts': accounts
    })