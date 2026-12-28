"""The birds' own colours (scripts/blender/farbodies.py grows them): eight columns, each from its foot (dark, or a feather's tip) to its head.
body, breast, feather, beak, leg, crest, eye, claw. The first of a kind is its model's; the rest are coats (coats.py)."""
TAN, BILL, LEG_, EYE_, CLAW_ = ('#8a4a1c', '#d8924a'), ('#3a3450', '#8a84a8'), ('#2a1824', '#6a4452'), ('#ff7a20', '#ffe07a'), ('#141018', '#3a3440')
def hawk(body, plume, crest, breast=TAN): return [body, breast, plume, BILL, LEG_, crest, EYE_, CLAW_]
STRIPS = {
    'hawkstrider': hawk(('#5a0c18', '#b02430'), ('#4a1c86', '#b02434'), ('#5a1ca0', '#e02c2c')),
    'hawkstrider-blue': hawk(('#0c1c5c', '#2450b8'), ('#1c8c44', '#1c4cb0'), ('#28a08c', '#2458d0')),
    'hawkstrider-black': hawk(('#141014', '#40363c'), ('#241c34', '#3c3238'), ('#1c181c', '#50464a')),
    'hawkstrider-purple': hawk(('#3c0c54', '#9028a8'), ('#2848b8', '#8c2090'), ('#2838c8', '#c028a8')),
    'hawkstrider-green': hawk(('#0c3c40', '#1c8484'), ('#4c7828', '#1c7060'), ('#3c9c20', '#18a8a0')),
    'hawkstrider-pink': hawk(('#48081c', '#981c2c'), ('#4c20a0', '#8c1c28'), ('#6820b8', '#d82438')),
    'hawkstrider-magenta': hawk(('#40104c', '#94248c'), ('#182c98', '#8c2878'), ('#1c28b8', '#d02c90')),
    'hawkstrider-white': hawk(('#8880a8', '#e8e4f0'), ('#9484c8', '#e4e4ec'), ('#b8b4c8', '#ffffff'), ('#4c4c98', '#c0b8e8')),
    'hawkstrider-silver': hawk(('#4c5c70', '#90a8c0'), ('#3858a0', '#847c94'), ('#5c88a8', '#a0a8b8'), ('#486c94', '#a8c8e0')),
    'hawkstrider-red': hawk(('#5c0808', '#b81414'), ('#38343c', '#a81414'), ('#54484c', '#e01818'), ('#4c2c20', '#a87850')),
    'hawkstrider-sunreaver': hawk(('#1c1830', '#4c4668'), ('#8c84a4', '#2c2448'), ('#504868', '#a8a4b4'), ('#6c3c20', '#c88850')),
    'rooster': [('#5a3418', '#b07a40'), ('#7a4a22', '#c89048'), ('#d86a2c', '#b87a3c'), ('#c86a14', '#ffb040'), ('#5a3a1c', '#a87440'), ('#b81c0c', '#ff4a24'), ('#e0c060', '#fff0a0'), ('#3a2818', '#7a5a38')],
    'ravenlord': [('#12141e', '#38405a'), ('#2e2236', '#6a5874'), ('#2c56d0', '#1a2030'), ('#0f6a90', '#3cc4e8'), ('#12121a', '#3c3c4c'), ('#3a34c0', '#20243c'), ('#9ae8ff', '#e8ffff'), ('#08080c', '#2c2c38')],
}
