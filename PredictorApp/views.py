from django.shortcuts import render
from .forms import PredictForm
from .ml_utils import predict_price

# Create your views here.
def predict(request):
    result = None
    result_display = None
    form = PredictForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        raw = predict_price(form.cleaned_data)
        result = raw

        if raw >= 10_000_000:
            result_display = f"NPR {raw/10_000_000:.2f} Crore"
        elif raw >= 100_000:
            result_display = f"NPR {raw/100_000:.2f} Lakh"
        else:
            result_display = f"NPR {raw:,.0f}"

    return render(request, 'predict.html', {
        'form': form,
        'result': result,
        'result_display': result_display
    })