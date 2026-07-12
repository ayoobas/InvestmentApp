from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate, login, logout
from django.db.models import Sum, Q
from accounts.models import Investor
from investments.models import InvestmentPackage, Investment, Dividend
from datetime import timedelta
from django.utils import timezone
from decimal import Decimal

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    data = request.data
    email = data.get('email')
    username = data.get('username')
    password = data.get('password')
    name = data.get('name')
    
    if not email or not username or not password or not name:
        return Response({'error': 'Email, username, password, and name are required.'}, status=400)
        
    if Investor.objects.filter(email=email).exists():
        return Response({'error': 'User with this email already exists.'}, status=400)
        
    if Investor.objects.filter(username=username).exists():
        return Response({'error': 'User with this username already exists.'}, status=400)
        
    age_val = data.get('age')
    age = int(age_val) if age_val and str(age_val).isdigit() else None

    investor = Investor.objects.create_user(
        email=email,
        username=username,
        password=password,
        name=name,
        age=age,
        gender=data.get('gender', ''),
        phone_number=data.get('phone_number', ''),
        address=data.get('address', ''),
        bank_account=data.get('bank_account', '')
    )
    
    if 'passport' in request.FILES:
        investor.passport = request.FILES['passport']
        investor.save()
        
    return Response({'message': 'Registration successful'}, status=201)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({'error': 'Username and password are required.'}, status=400)
        
    try:
        user = Investor.objects.get(Q(username=username) | Q(email=username))
        if user.check_password(password) and not user.is_staff:
            login(request, user)
            return Response({'message': 'Login successful'})
    except (Investor.DoesNotExist, Investor.MultipleObjectsReturned):
        pass
        
    return Response({'error': 'Invalid credentials'}, status=401)

@api_view(['POST'])
def logout_view(request):
    logout(request)
    return Response({'message': 'Logged out successfully'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):
    investments = request.user.investments.all()
    amount_invested = investments.aggregate(Sum('investment_amount'))['investment_amount__sum'] or 0
    expected_profit = investments.aggregate(Sum('expected_profit'))['expected_profit__sum'] or 0
    total_maturity = investments.aggregate(Sum('total_maturity'))['total_maturity__sum'] or 0
    dividends_paid = request.user.investments.filter(dividends__status='Paid').aggregate(Sum('dividends__amount'))['dividends__amount__sum'] or 0
    
    return Response({
        'amount_invested': amount_invested,
        'expected_profit': expected_profit,
        'total_maturity': total_maturity,
        'dividend_paid': dividends_paid,
        'investor_name': request.user.name
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def invest(request):
    package_id = request.data.get('package_id')
    amount = request.data.get('amount')
    
    try:
        package = InvestmentPackage.objects.get(id=package_id)
    except InvestmentPackage.DoesNotExist:
        return Response({'error': 'Invalid package'}, status=400)
        
    amount = Decimal(amount) if amount else package.amount
    
    roi_percentage = package.roi_percentage
    profit = amount * roi_percentage / Decimal('100')
    total = amount + profit
    maturity_date = timezone.now() + timedelta(days=30 * package.duration_months)
    
    investment = Investment.objects.create(
        investor=request.user,
        package=package,
        investment_amount=amount,
        roi_percentage=roi_percentage,
        expected_profit=profit,
        total_maturity=total,
        maturity_date=maturity_date,
        status='Running'
    )
    
    return Response({'message': 'Investment created successfully', 'investment_id': investment.id}, status=201)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def investments(request):
    investments = request.user.investments.all().order_by('-investment_date')
    data = []
    for inv in investments:
        months_remaining = max(0, (inv.maturity_date - timezone.now()).days // 30)
        data.append({
            'id': inv.id,
            'package_name': inv.package.name if inv.package else 'Custom',
            'amount': str(inv.investment_amount),
            'expected_profit': str(inv.expected_profit),
            'roi_percentage': str(inv.roi_percentage),
            'investment_date': inv.investment_date,
            'maturity_date': inv.maturity_date,
            'months_remaining': months_remaining,
            'total_maturity': str(inv.total_maturity),
            'status': inv.status
        })
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    user = request.user
    return Response({
        'name': user.name,
        'email': user.email,
        'age': user.age,
        'gender': user.gender,
        'phone_number': user.phone_number,
        'address': user.address,
        'bank_account': user.bank_account,
        'passport_url': request.build_absolute_uri(user.passport.url) if user.passport else None,
        'date_registered': user.date_registered
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def pay_dividend(request):
    investment_id = request.data.get('investment_id')
    try:
        investment = request.user.investments.get(id=investment_id)
    except Investment.DoesNotExist:
        return Response({'error': 'Investment not found'}, status=404)
        
    dividend = Dividend.objects.create(
        investment=investment,
        amount=investment.expected_profit, # Assuming dividend is the expected profit for now, specs say Pay Dividend button creates dividend record
        status='Paid'
    )
    
    investment.status = 'Completed'
    investment.save()
    
    return Response({'message': 'Dividend paid successfully', 'dividend_id': dividend.id}, status=201)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dividends(request):
    dividends = Dividend.objects.filter(investment__investor=request.user).order_by('-payment_date')
    data = []
    for div in dividends:
        data.append({
            'id': div.id,
            'investment_id': div.investment.id,
            'amount': str(div.amount),
            'payment_date': div.payment_date,
            'status': div.status
        })
    return Response(data)

# --- Staff Endpoints ---

@api_view(['POST'])
@permission_classes([AllowAny])
def staff_register_view(request):
    data = request.data
    email = data.get('email')
    username = data.get('username')
    password = data.get('password')
    name = data.get('name')
    access_code = data.get('access_code')
    
    if access_code != 'STAFF2026':
        return Response({'error': 'Invalid access code.'}, status=403)
        
    if not email or not username or not password or not name:
        return Response({'error': 'Email, username, password, and name are required.'}, status=400)
        
    if Investor.objects.filter(email=email).exists():
        return Response({'error': 'User with this email already exists.'}, status=400)
        
    if Investor.objects.filter(username=username).exists():
        return Response({'error': 'User with this username already exists.'}, status=400)

    investor = Investor.objects.create_user(
        email=email,
        username=username,
        password=password,
        name=name,
    )
    investor.is_staff = True
    investor.save()
        
    return Response({'message': 'Staff registration successful'}, status=201)


@api_view(['POST'])
@permission_classes([AllowAny])
def staff_login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({'error': 'Username and password are required.'}, status=400)
        
    try:
        user = Investor.objects.get(Q(username=username) | Q(email=username))
        # Note: We must verify the user is a staff member.
        if user.check_password(password) and user.is_staff:
            login(request, user)
            return Response({'message': 'Staff login successful'})
    except (Investor.DoesNotExist, Investor.MultipleObjectsReturned):
        pass
        
    return Response({'error': 'Invalid credentials or you are not an authorized staff member'}, status=401)

@api_view(['POST'])
def staff_logout_view(request):
    if not request.user.is_staff:
        return Response({'error': 'Unauthorized'}, status=403)
    logout(request)
    return Response({'message': 'Staff logged out successfully'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def staff_dashboard(request):
    if not request.user.is_staff:
        return Response({'error': 'Unauthorized'}, status=403)
        
    investors_count = Investor.objects.filter(is_staff=False).count()
    active_investments_count = Investment.objects.filter(status='Running').count()
    total_amount_invested = Investment.objects.aggregate(Sum('investment_amount'))['investment_amount__sum'] or 0
    
    threshold_date = timezone.now() + timedelta(days=30)
    maturing_soon = Investment.objects.filter(status='Running', maturity_date__lte=threshold_date).count()
    
    return Response({
        'total_investors': investors_count,
        'active_investments': active_investments_count,
        'total_amount_invested': total_amount_invested,
        'investments_maturing_soon': maturing_soon,
        'staff_name': request.user.name
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def staff_investors_list(request):
    if not request.user.is_staff:
        return Response({'error': 'Unauthorized'}, status=403)
        
    investors = Investor.objects.filter(is_staff=False).order_by('-date_registered')
    data = []
    
    # We will need to return their investments summary
    for inv in investors:
        active_invests = inv.investments.filter(status='Running')
        if active_invests.exists():
            latest = active_invests.latest('investment_date')
            package = latest.package.name if latest.package else 'Custom'
            amount = latest.investment_amount
            period = str(latest.package.duration_months) + " Months" if latest.package else "Custom"
            maturity = latest.maturity_date
            status = 'Active'
        else:
            package = 'None'
            amount = 0
            period = 'N/A'
            maturity = None
            status = 'Inactive'
            
        data.append({
            'id': inv.id,
            'name': inv.name,
            'phone': inv.phone_number,
            'package': package,
            'amount_invested': str(amount),
            'investment_period': period,
            'maturity_date': maturity,
            'status': status
        })
        
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def staff_investor_detail(request, pk):
    if not request.user.is_staff:
        return Response({'error': 'Unauthorized'}, status=403)
        
    try:
        user = Investor.objects.get(id=pk, is_staff=False)
    except Investor.DoesNotExist:
        return Response({'error': 'Investor not found'}, status=404)
        
    # Return personal info and a list of their investments
    investments_list = []
    for inv in user.investments.all().order_by('-investment_date'):
        investments_list.append({
            'id': inv.id,
            'package': inv.package.name if inv.package else 'Custom',
            'amount_invested': str(inv.investment_amount),
            'roi_percentage': str(inv.roi_percentage),
            'expected_profit': str(inv.expected_profit),
            'total_maturity': str(inv.total_maturity),
            'investment_date': inv.investment_date,
            'duration_months': inv.package.duration_months if inv.package else "Custom",
            'maturity_date': inv.maturity_date,
            'status': inv.status
        })
        
    return Response({
        'personal_info': {
            'name': user.name,
            'phone_number': user.phone_number,
            'email': user.email,
            'address': user.address
        },
        'investments': investments_list
    })
