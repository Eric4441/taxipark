
'''
# Create your views here.
#Takopark uchun TZ yozish
#1. Taksopark haqida umumiy malumot: Nomi, Manzili, Tel raqami, ish kunlari va soati
#2. Taksopark dagi mashinalar haqida malumot: modeli, rangi, davlat raqami, ishlab chiqarilgan yili;
#3. Taksoparkdagi Haydovchilar haqida malumot: Ismi, Familiyasi, Yoshi, Haydovchilik guvohnomasi seriyasi, Pasport seriyasi;
#4. Haydovchilarning umumiy daromadi: 30 kun uchun, 1 kun uchun, bir xafta uchun
#5. Taksoparkning hizmati narxi umumiy: foyzda, sumda
#6. Mijozlar fiklrai ballda
#7. Eng yuqori reytingli haydovchi
#8. Eng past reytingli haydovchi
#9. Xaydovchilar uchun bonuslar 
#10. Yulovchilar uchun bonuslar
#11. Eng kop buyurtma bergan mijoz
#12. Eng kop buyurtma bajargan xaydovchi


'''

from django.shortcuts import render, redirect
from .models import orders, drivers
from .forms import DriverForm, OrderForm  # Formalarni import qilamiz

def index(request):
    all_orders = orders.objects.all()
    all_drivers = drivers.objects.all()
    return render(request, 'index.html', {
        'orders': all_orders,
        'drivers': all_drivers
    })

def add_driver(request):
    if request.method == 'POST':
        form = DriverForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = DriverForm()
    return render(request, 'add_driver.html', {'form': form})

def add_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = OrderForm()
    return render(request, 'add_order.html', {'form': form})
