from django.shortcuts import redirect, render ,get_object_or_404
from .models import Product, Cart, UserInfo,Order, OrderItem
from django.contrib.auth.views import LoginView
from django.views.generic import ListView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponse


# Create your views here.

def home_page(request):
    products = Product.objects.all()
    return render(request, 'home_page.html', {'products': products} )

def shop_product(request):
    products = Product.objects.all()
    return render(request, 'shop_page.html', {'products': products} )

# def edit_product(request):
#     products = Product.objects.all()
#     return render(request, 'edit-page.html', {'products': products})

class EditPproduct(LoginRequiredMixin, ListView):
    model = Product
    context_object_name = 'products'
    template_name = 'edit-page.html'
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

class ProductCreate(LoginRequiredMixin, CreateView):
    model = Product
    fields = '__all__'

    success_url = '/shop/edit'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

class ProductUpdate(LoginRequiredMixin, UpdateView):
    model = Product
    fields = '__all__'
    success_url = '/shop/edit'
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)
    
class ProductDelete(LoginRequiredMixin, DeleteView):
    model = Product
    success_url = '/shop/edit'
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity':1}
            )

    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
            
        cart, created = Cart.objects.get_or_create(
            session_key=session_key,
            product=product,
            defaults={'quantity': 1}
            )
        
    if not created:
        cart.quantity += 1
        cart.save()
    return HttpResponse(status=204)

def calc(cart):
    subtotal = 0
    for i in cart:
        mul = i.product.price * i.quantity
        subtotal += mul
    if subtotal == 0:
        shipping = 0
    else:
        shipping = 3
    total = subtotal + shipping
    return subtotal, shipping, total


def cart_view(request):

    if request.user.is_authenticated:
        cart= Cart.objects.filter(user=request.user)

    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart = Cart.objects.filter(session_key=session_key)

    subtotal, shipping, total = calc(cart)

    return render(request, 'cart.html', {
        'carts': cart,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    })


def update_cart(request, product_id):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(
            user=request.user,
            product_id=product_id,
            defaults={'quantity': 0}
        )
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key

        cart, created = Cart.objects.get_or_create(
            session_key=session_key,
            product_id=product_id,
            defaults={'quantity': 0}
        )

    action = request.POST.get('action')

    if action == 'plus':
        cart.quantity += 1
        cart.save()
    elif action == 'minus':
        cart.quantity -= 1
        if cart.quantity <= 0:
            cart.delete()
        else:
            cart.save()

    return redirect('cart')


class OrderProduct(CreateView):
    model = UserInfo
    fields = ['full_name', 'phone', 'city', 'address']
    template_name = 'order-info.html'
    success_url = '/shop'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            cart = Cart.objects.filter(user=request.user)
        else:
            session_key = request.session.session_key
            cart = Cart.objects.filter(session_key=session_key)

        if not cart.exists():
            return redirect('cart')  

        return super().dispatch(request, *args, **kwargs)

    @transaction.atomic
    def form_valid(self, form):
        if self.request.user.is_authenticated:
            form.instance.user = self.request.user
        else:
            form.instance.user = None #will edit

        user_info = form.save()
        
        if self.request.user.is_authenticated:
            cart = Cart.objects.filter(user=self.request.user)
        else:
            session_key = self.request.session.session_key
            cart = Cart.objects.filter(session_key=session_key)

        subtotal, shipping, total = calc(cart)
        
        order = Order.objects.create(
            user=self.request.user if self.request.user.is_authenticated else None,
            user_info=user_info,
            total_price=total
        )

        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

        cart.delete()

        return super().form_valid(form)



# login
class LogIn(LoginView):
    template_name = 'login.html'

@ensure_csrf_cookie
def signup(request):
    error_message = ''
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('shop_product')
        else:
            error_message = 'Invalid sign up - try again'
    else:
        form = UserCreationForm()
    context = {'form': form, 'error_message': error_message}
    return render(request, 'signup.html', context)


