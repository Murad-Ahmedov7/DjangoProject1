from django.core.paginator import Paginator
from django.shortcuts import render

from ecommerce.forms import ProductForm
from ecommerce.models import Product


# Create your views here.

def product_list(request):
    q = (request.GET.get('q') or "").strip()
    qs = Product.objects.all()

    paginator = Paginator(qs, 5)
    page = request.GET.get('page') or 1
    page_obj = paginator.get_page(page)

    return render(request, 'ecommerce/product_list.html',
                  {'page_obj': page_obj,
                   "products": page_obj.object_list,
                   "q": q})


def post_create(request):
    if request.method == "GET":
        form=ProductForm()
        return render(request, 'ecommerce/product_form.html', {'form': form,"mode":"create"})

    form=ProductForm()

