"""Shared pieces for the build scripts in this folder: Skool Toolkit lessons and HTML helpers."""
import html
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def e(s):
    return html.escape(s, quote=True)


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def modal_markup():
    """The info, video and confirm modals, copied from bodyweight-rope.html."""
    old = open(os.path.join(ROOT, 'bodyweight-rope.html'), encoding='utf-8').read()
    return old[old.index('        <!-- Info Modal -->'):old.index('    </header>')]


# ---------------------------------------------------------------- Mobility Toolkit lessons
# Skool lesson title and md= id for each Toolkit week (1–4) and day (1–6).
SKOOL = 'https://www.skool.com/movesmethod/classroom/828d6756?md='
UPPER = 'Shoulders, Spine, Hamstrings, Hips, Wrists'
LOWER = 'Shoulders, Ankles, Knees'
TOOLKIT = {
    1: {1: (UPPER, '19819df8dae9425fa30a3718a5d5a91b'), 2: (LOWER, 'd9d56497e21d4df784b4bdc72073c934'),
        3: ('Flow 1', '1c632f66d29a4bcb922434041606a763'), 4: (UPPER, 'a625eb49d41648b6b39e165c06a147e1'),
        5: (LOWER, '14be5d901a1c446db2edefcc650ddcbd'), 6: (UPPER, 'fbf8e67082ae48e497593ff7966454a8')},
    2: {1: (UPPER, '6fae5cbe4cf1497fbe85998fef681c43'), 2: (LOWER, '759b7464834a4e299ee081680f789786'),
        3: ('Flow 2', '4642157547784cc286d489b2f3a74a53'), 4: (UPPER, '23c834b879194699a9af390be8d5994f'),
        5: (LOWER, '5fb14054a1834922b863717607b48d3e'), 6: (UPPER, '75f7033a37f9424b99e6b67ce3aa5f61')},
    3: {1: (UPPER, '67e3ecac984349c6a3ca2205d4644f2b'), 2: (LOWER, '882abc91a8ff45ef98d938eb259e4724'),
        3: ('Flow 3', '1b0fd06851464e4e9e952c58c7528432'), 4: (UPPER, 'f6d92e15619249caad335b0c772a7eaf'),
        5: (LOWER, 'a9f0ffb3c25b4599bfa5a5ac27a6ec16'), 6: (UPPER, '619ab2c911d646de814f4a991a56a194')},
    4: {1: (UPPER, '458e9755d4304826bd0815a412377c34'), 2: ('Flow 1', 'e3f0cc9627414e5683b4247781d04028'),
        3: (LOWER, '2cdd625ad8ff4e9d8d3ed33225563ebe'), 4: ('Flow 2', '1a43914dd4fa401583cc2b4bf58978f3'),
        5: (UPPER, 'f25649e489dc49e9884bb738ca882254'), 6: ('Flow 3', '7a861b4ed2ed41a6aafa3ada83f9dae2')},
}
