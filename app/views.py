from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.views import  View
from .models import Customer,Product,Cart,OrderPlaced
# def home(request):
#  return render(request, 'app/home.html')
class ProductView(View):
 def get(self, request):
  topwears=Product.objects.filter(category='TW')
  mobilewears=Product.objects.filter(category='M')
  bottomwears=Product.objects.filter(category='BW')
  leptopwears=Product.objects.filter(category='L')

  return render(request,'app/home.html',{'topwears':topwears,'bottomwears':bottomwears,'mobilewears':mobilewears,'leptopwears':leptopwears})



# def product_detail(request):
#  return render(request, 'app/productdetail.html')
class ProductDetailView(View):
 def get(self,request,pk):
  product=Product.objects.get(pk=pk)
  return render(request,'app/productdetail.html',{'product':product})

def _get_session_cart(request):
 cart = request.session.get('cart', {})
 return {str(product_id): int(quantity) for product_id, quantity in cart.items() if int(quantity) > 0}


def _save_session_cart(request, cart):
 request.session['cart'] = cart
 request.session.modified = True


def _cart_details(request):
 cart = _get_session_cart(request)
 cart_items = []
 amount = 0
 for product_id, quantity in cart.items():
  product = Product.objects.filter(id=int(product_id)).first()
  if product:
   line_total = float(product.discounted_price) * quantity
   amount += line_total
   cart_items.append({'product': product, 'quantity': quantity, 'line_total': line_total})
 shipping = 70 if cart_items else 0
 return cart_items, amount, shipping, amount + shipping


def add_to_cart(request, pk):
 product = get_object_or_404(Product, pk=pk)
 cart = _get_session_cart(request)
 product_id = str(product.id)
 cart[product_id] = cart.get(product_id, 0) + 1
 _save_session_cart(request, cart)
 messages.success(request, f'{product.title} added to your cart.')
 return redirect('add-to-cart')


def cart_view(request):
 cart_items, amount, shipping, total = _cart_details(request)
 return render(request, 'app/addtocart.html', {
  'cart_items': cart_items,
  'amount': amount,
  'shipping': shipping,
  'total': total,
 })


@require_POST
def update_cart_quantity(request, pk):
 product = get_object_or_404(Product, pk=pk)
 cart = _get_session_cart(request)
 product_id = str(product.id)
 if request.POST.get('action') == 'increase':
  cart[product_id] = cart.get(product_id, 0) + 1
 else:
  quantity = cart.get(product_id, 1) - 1
  if quantity > 0:
   cart[product_id] = quantity
  else:
   cart.pop(product_id, None)
 _save_session_cart(request, cart)
 return redirect('add-to-cart')


@require_POST
def remove_from_cart(request, pk):
 cart = _get_session_cart(request)
 cart.pop(str(pk), None)
 _save_session_cart(request, cart)
 messages.info(request, 'Item removed from your cart.')
 return redirect('add-to-cart')


def buy_now(request):
 if request.GET.get('pk'):
  product = get_object_or_404(Product, pk=request.GET['pk'])
  cart = _get_session_cart(request)
  product_id = str(product.id)
  cart[product_id] = cart.get(product_id, 0) + 1
  _save_session_cart(request, cart)
 return redirect('checkout')

def profile(request):
 return render(request, 'app/profile.html')

def address(request):
 return render(request, 'app/address.html')

def orders(request):
 return render(request, 'app/orders.html')

def change_password(request):
 return render(request, 'app/changepassword.html')

# this line represented by the mobile data and filter the mobile into brand name

def mobile(request, data=None):
 if data == None: # type: ignore
  mobiles = Product.objects.filter(category='M')
 elif data =='Redmi' or data == 'Samsung':
  mobiles = Product.objects.filter(category='M').filter(brand=data)
 elif data =='below':
  mobiles = Product.objects.filter(category='M').filte(discounted_price__lt=10000)
 elif data =='above':
  mobiles = Product.objects.filter(category='M').filter(discounted_price__gt=10000)
 return render(request, 'app/mobile.html',{'mobiles':mobiles})

def login(request):
 return render(request, 'app/login.html')

def customerregistration(request):
 return render(request, 'app/customerregistration.html')

def checkout(request):
 return render(request, 'app/checkout.html')
