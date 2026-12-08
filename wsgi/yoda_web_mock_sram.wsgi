#!/usr/bin/env python3

import os
import sys

sys.path.append('/var/www/webmock/yoda-web-mock')

from yoda_web_mock import app

os.environ["MOCK_TYPE"]="sram"
os.environ["LOGFILE"]="/var/www/webmock/log/mock-sram.log"
application = app.create_app()
