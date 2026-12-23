"""Where things are: HERE these scripts, SET which continent (WOW_SET: none for the first two, or northrend), TAB its
tables, W the working folder (WOW_MAPS, default /tmp/wk/)."""
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
SET=os.environ.get('WOW_SET','')
TAB=HERE+(SET+'/' if SET else '')
W=os.environ.get('WOW_MAPS','/tmp/wk').rstrip('/')+'/'
