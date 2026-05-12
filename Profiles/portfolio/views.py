# portfolio/views.py

import os
from django.shortcuts import render
from django.http import FileResponse, Http404
from django.conf import settings


def index(request):
    """Render the portfolio page — maps to portfolio/templates/profile.html"""
    return render(request, 'profile.html')


def download_cv(request):
    cv_path = settings.BASE_DIR / 'static' / 'docs' / 'sobin_cv.pdf'
    
    print("=== CV DEBUG ===")
    print("BASE_DIR:", settings.BASE_DIR)
    print("CV path:", cv_path)
    print("Exists:", os.path.exists(cv_path))
    print("================")
    
    if not os.path.exists(cv_path):
        raise Http404("CV not found. Place it at static/docs/sobin_cv.pdf")
    
    return FileResponse(
        open(cv_path, 'rb'),
        as_attachment=True,
        filename='Sobin_Thomas_Sony_CV.pdf'
    )