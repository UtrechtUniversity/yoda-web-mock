#!/usr/bin/env python3

import os
import sys

sys.path.append('/var/www/webmock/yoda-web-mock')

from yoda_web_mock import app

os.environ["MOCK_TYPE"]="datacite"
os.environ["LOGFILE"]="/var/www/webmock/log/mock-datacite.log"
application = app.create_app()
