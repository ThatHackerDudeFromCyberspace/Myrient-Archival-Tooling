#!/bin/sh
python url_generator.py
aria2c -i ./urls.txt -j 16 -x 16