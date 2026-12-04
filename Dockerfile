FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    GRADIO_ANALYTICS_ENABLED=False \
    MPLCONFIGDIR=/tmp/matplotlib
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY --chmod=644 *.py ./
COPY --chmod=644 estilo.css ./
COPY --chmod=644 assets/fonts/*.ttf assets/fonts/*-OFL.txt ./assets/fonts/
RUN useradd --create-home --uid 10001 appuser \
    && chmod 755 /app/assets /app/assets/fonts
USER appuser
EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=5s --start-period=90s --retries=3 \
  CMD python -c "import os,urllib.request; urllib.request.urlopen('http://127.0.0.1:'+os.getenv('PORT','7860')+'/',timeout=4)"
CMD ["python", "app.py"]
