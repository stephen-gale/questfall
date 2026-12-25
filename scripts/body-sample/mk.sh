cd /home/user/work/build; for w in bare scarlet; do python3.11 build.py out $w > log.$w 2>&1 & done; wait; grep -h "TRIS\|Error\|mouth\|line " log.*
