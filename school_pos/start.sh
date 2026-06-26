#!/bin/bash
gunicorn school_pos.wsgi --bind 0.0.0.0:$PORT --log-file -
