# The Alliance's blue cloak, worn over their own class's Tier 9 by its Faction Champions in the Trial of the Crusader: the cloak alone, a sheet for each kind of body
# (`cape=`, scripts/villains/people.py). The Horde's is the same cut and scrolls in red (suits_people_i2.py, `cape`).
from bosshide import *
from setkit import *
from suits_people_i1 import HORDE
from suits_people_i2 import cape

for kind, body in (('plate', 'knight'), ('leather', 'rogue'), ('cloth', 'mage')):
    with suit(f'{kind}550', body):
        cape(HORDE, lean=10, R='cloth:1c2a86', G_='gold:b89a5c', DK='leather:1c1640', hot='glow:58c8ff', em=('leather:6c4a58', 'e8d49c', '1468d0', '9ce4ff', '1a78e0', '0c0c30'))
# (for whoever looks for which file a sheet is in: suit('plate550') suit('leather550') suit('cloth550'))
