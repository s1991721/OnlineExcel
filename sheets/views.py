from django.shortcuts import render

# Create your views here.


def sheet_view(request):
    # 后面如果要传别的参数可以加 context，这里先简单点
    return render(request, "sheet.html")
