FROM python:3.13-slim@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f
ARG VERSION
ARG REVISION
LABEL org.opencontainers.image.version=$VERSION \
      org.opencontainers.image.revision=$REVISION
ENV VERSION=$VERSION PYTHONPATH=/srv/app.pyz PYTHONDONTWRITEBYTECODE=1
COPY app.pyz /srv/app.pyz
USER 65532:65532
CMD ["python", "-m", "server"]
