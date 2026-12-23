"""Where things are: HERE the tables beside these scripts, W the working folder (WOW_MAPS, default /tmp/wk/)."""
import os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
W=os.environ.get('WOW_MAPS','/tmp/wk').rstrip('/')+'/'
