from prometheus_flask_exporter.multiprocess import GunicornInternalPrometheusMetrics


def add_metrics(app):
    # The health checks would drown the real traffic, so they are not counted.
    GunicornInternalPrometheusMetrics(app, excluded_paths=["/api/healthz", "/api/readyz"])