import os

# Force everything to look at the Docker internal network and local files
METAFLOW_DEFAULT_METADATA = "service"
METAFLOW_SERVICE_URL = "http://metadata:8080"
METAFLOW_DEFAULT_DATASTORE = "local"
METAFLOW_DATASTORE_SYSROOT_LOCAL = "/code"