"""Generates winter-2027.html: "2027 Winter", an 8-week Mobility Toolkit + Circuits + Cardio plan.

Edit the plan here, then run: python scripts/build_winter_2027.py
Don't hand-edit winter-2027.html; it gets overwritten.

The plan:
- Lunch Mon/Wed/Fri (work-from-home days, ~20 min): one Mobility Toolkit lesson. Each Toolkit week is
  spread over two plan weeks (lessons 1–3, then 4–6), so the cycle is 8 weeks.
- Tue and Thu nights: full-body circuits (strength + moderate cardio), on days without a Toolkit lesson.
  Across the week they cover squat, hinge, push, vertical and horizontal pull, carry and core
  (dead bug + side plank Tue, suitcase carry + bird dog Thu). No overhead
  pressing: the Toolkit already works the shoulders at every lesson.
- Mon, Wed and Sat nights: 30–60 min of moderate cardio picked from a menu; the bike on no more than 2 of the 3.
- Fri and Sun nights: rest.
Numbers step up every two weeks (one "block" per Toolkit week). Circuits stay at 3 rounds and progress by
reps and weight; a 4th round is optional only in the last block. The user is 46, so nothing is all-out.

Each day has one version per week (.week-variant[data-week]); the Week stepper shows one.
Checkboxes carry a data-key (<day>-w<week>-<exercise-slug>) so ticks are saved by name.
"""
import os

from plan_common import SKOOL, TOOLKIT, e, modal_markup, slug

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = 'winter-2027.html'
PREFIX = 'winter-2027-cb-'
WEEK_KEY = 'winter-2027-week'
WEEKS = 8

# ---------------------------------------------------------------- Exercise library
YT = 'https://www.youtube.com/results?search_query='
ZONE2 = 'Zone 2: an easy pace where you can talk in full sentences, at 80–90 rpm on the bike.'
EX = {
    'Easy bike warm-up': ('Spin easy to warm up before the circuit.', None),
    'Pull-up': ("Hang from the bar, hands just wider than your shoulders, palms facing away. Pull until your chin clears the bar, then lower all the way under control. Can't hit the reps? Jump up and lower slowly for 3–5 seconds instead.", 'pull+up+form+beginner'),
    'Chin-up': ("Hang from the bar, hands shoulder-width apart, palms facing you. Pull until your chin clears the bar, then lower all the way under control. Can't hit the reps? Jump up and lower slowly for 3–5 seconds instead.", 'chin+up+form'),
    'Push-up': ('Hands under your shoulders, body in a straight line from head to heels. Lower until your chest is a fist above the floor, then press up. Too hard? Put your hands on the bench.', 'push+up+proper+form'),
    'Goblet squat': ('Hold a kettlebell at your chest and squat down between your knees, chest up, then stand.', 'kettlebell+goblet+squat+form'),
    'Kettlebell swing': ('Hinge at the hips and hike the kettlebell back between your legs, then snap your hips forward to swing it to chest height. The power comes from your hips, not your arms.', 'kettlebell+swing+form+beginner'),
    'Side plank': ('Support yourself on one forearm and the side of your feet, keeping a straight line from head to heels. Knees down if it hurts your shoulder.', 'side+plank+form'),
    'Bird dog': ('On hands and knees, extend the opposite arm and leg, hold for 2 seconds without rotating your hips, then return.', 'bird+dog+exercise+form'),
    'Dead bug': ('Lie on your back, arms up and knees over hips. Slowly lower the opposite arm and leg while keeping your lower back pressed into the floor.', 'dead+bug+exercise+form'),
    'Bike, brisk': ('Pedal at a brisk but steady pace, where you can still speak in short sentences. Not a sprint.', None),
    'One-arm dumbbell row': ('Brace one hand and knee on the bench, keep your back flat, and pull the dumbbell toward your hip. Lower it slowly.', 'one+arm+dumbbell+row+bench+form'),
    'Suitcase carry': ('Carry a heavy kettlebell or dumbbell in one hand at your side and walk tall without leaning toward the weight. Switch hands halfway.', 'suitcase+carry+form'),
    'Dumbbell bench press': ('Lie on the bench with the dumbbells over your chest. Lower them to the sides of your chest, elbows about 45 degrees from your body, then press up.', 'dumbbell+bench+press+form'),
    'Dumbbell Romanian deadlift': ('Hold dumbbells in front of your thighs, soften your knees, and hinge at the hips to lower them along your legs until you feel your hamstrings, then stand tall.', 'dumbbell+romanian+deadlift+form'),
    'Bike, zone 2': (ZONE2, None),
    'Bike tempo': ('10 min easy, then blocks of 5 min at a moderately hard pace (short sentences only) with 3 min easy between. Finish easy. Never all-out.', None),
    'Step & swing circuit': ('No bike. Move steadily through 10 bench step-ups each leg, 15 light kettlebell swings, 20 high-knee marches and 10 bodyweight squats. Repeat without long breaks until the time is up, at a pace where you can still talk.', 'bench+step+up+form'),
    'Shadow boxing rounds': ('No bike. Box the air at a steady, moderate pace for 3 minutes (jabs, crosses and hooks, light on your feet), then march easy for 1 minute. Repeat until the time is up.', 'shadow+boxing+workout+beginner'),
    'Bike + floor mix': ('Split the time into three: easy bike, then the step & swing circuit, then easy bike again. Counts as a bike night.', None),
}

# Per-block numbers. Block 1 = weeks 1–2 (Toolkit Week 1), block 2 = weeks 3–4, and so on.
BLOCK = {
    1: dict(rounds='3 Rounds', pull='3–5 reps', push='8–10 reps', squat='10 reps', swing='15 reps',
            bench='10 reps', row='10 each side', rdl='10 reps', carry='20 steps each hand', plank='20–30 sec each side', short='30 min', long='45 min'),
    2: dict(rounds='3 Rounds', pull='4–6 reps', push='10–12 reps', squat='12 reps', swing='15 reps',
            bench='10 reps, heavier', row='10 each side, heavier', rdl='10 reps, heavier', carry='20 steps each hand',
            plank='25–30 sec each side', short='35 min', long='50 min'),
    3: dict(rounds='3 Rounds', pull='5–7 reps', push='12–15 reps', squat='12 reps, heavier', swing='20 reps',
            bench='12 reps', row='12 each side', rdl='12 reps', carry='25 steps each hand', plank='30–35 sec each side', short='40 min', long='55 min'),
    4: dict(rounds='3–4 Rounds', pull='6–8 reps', push='15 reps', squat='12 reps, heavier', swing='20 reps, heavier',
            bench='12 reps, heavier', row='12 each side, heavier', rdl='12 reps, heavier', carry='25 steps each hand',
            plank='30–40 sec each side', short='45 min', long='60 min'),
}


class Variant:
    """Builds the HTML for one day in one week."""

    def __init__(self, day, week):
        self.day, self.week, self.parts, self.keys = day, week, [], set()

    def add(self, line):
        self.parts.append(line)

    def item(self, name, reps, desc=None):
        key = f'{self.day}-w{self.week}-{slug(name)}'
        assert key not in self.keys, key
        self.keys.add(key)
        d, q = EX.get(name, (desc, None))
        desc = desc or d
        video = f'\n                        data-video="{e(YT + q)}"' if q else ''
        return f'''                <li><label class="exercise-label"><input type="checkbox" data-key="{key}"><span class="exercise-name">{e(name)}</span><span
                            class="exercise-reps">{e(reps)}</span></label><button class="info-icon" data-name="{e(name)}"
                        data-desc="{e(desc)}"{video}
                        onclick="openInfoModal(event, this)">i</button></li>'''

    def ul(self, *items):
        self.add('            <ul>\n' + '\n'.join(self.item(*i) for i in items) + '\n            </ul>')

    def note(self, text):
        self.add(f'            <div class="note">{text}</div>')

    def equipment(self, text):
        self.add(f'            <div class="equipment"><strong>Equipment:</strong> {text}</div>')

    def heading(self, text, rounds=None):
        r = f' <span class="rounds">{rounds}</span>' if rounds else ''
        self.add(f'            <h2>{text}{r}</h2>')

    def option(self, letter):
        self.add(f'            <div class="option-label">Option {letter}</div>')


def toolkit_numbers(week, slot):
    """Toolkit week and lesson for plan week 1–8 and lunch slot 1–3 (Mon, Wed, Fri)."""
    return (week + 1) // 2, slot + (0 if week % 2 else 3)


def lunch(v, slot):
    tw, n = toolkit_numbers(v.week, slot)
    title, md = TOOLKIT[tw][n]
    v.heading('Lunch: Mobility Toolkit')
    v.add(f'            <a class="toolkit-link" href="{SKOOL}{md}" target="_blank" rel="noopener">&#9654; Mobility Toolkit: Week {tw}, Day {n}, {e(title)}</a>')
    v.ul(('Toolkit lesson', f'Wk {tw}, Day {n}', f'Follow the Week {tw}, Day {n} lesson on Skool: {title}.'))
    return tw, n, title


def cardio(v, minutes):
    v.heading('Tonight: Cardio')
    v.note(f'<strong>Pick one, {minutes}, at a moderate pace</strong> (you can talk in sentences). Use the bike '
           'on no more than 2 of your 3 cardio nights this week; options C and D don\'t use it.')
    v.option('A')
    v.ul(('Bike, zone 2', minutes))
    v.option('B')
    v.ul(('Bike tempo', minutes))
    v.option('C')
    v.ul(('Step & swing circuit', minutes))
    v.option('D')
    v.ul(('Shadow boxing rounds', minutes))
    v.option('E')
    v.ul(('Bike + floor mix', minutes))


SORE = '<strong>Sore or tired?</strong> Do one round fewer. Skip pull-ups or chin-ups if your elbows or shoulders complain.'
REST = ('<strong>Rest:</strong> move from one exercise to the next with little rest; '
        '1–2 min between rounds. Pick weights you could lift 2–3 more times.')


def circuit(v, name, rounds, items):
    v.heading(f'Tonight: {name}')
    v.equipment('Pull-up bar, bench, dumbbells, kettlebell, bike')
    v.ul(('Easy bike warm-up', '5 min'))
    v.note(SORE)
    v.heading('Circuit', rounds)
    v.note(REST)
    v.ul(*items)


DAYS = [('monday', 'Monday'), ('tuesday', 'Tuesday'), ('wednesday', 'Wednesday'), ('thursday', 'Thursday'),
        ('friday', 'Friday'), ('saturday', 'Saturday'), ('sunday', 'Sunday')]


def build(day, week):
    """Returns (title, overview summary, Variant) for one day in one week."""
    v = Variant(day, week)
    b = BLOCK[(week + 1) // 2]

    if day in ('monday', 'wednesday'):
        tw, n, title = lunch(v, 1 if day == 'monday' else 2)
        cardio(v, b['short'])
        return 'Toolkit + Cardio', f'Toolkit Day {n} at lunch; cardio {b["short"]}', v
    if day == 'tuesday':
        circuit(v, 'Circuit A — Squat, Push, Pull', b['rounds'], [
            ('Pull-up', b['pull']),
            ('Push-up', b['push']),
            ('Goblet squat', b['squat']),
            ('Kettlebell swing', b['swing']),
            ('Dead bug', '8 each side, slow'),
            ('Side plank', b['plank']),
            ('Bike, brisk', '2 min')])
        return 'Circuit A', f'Circuit A (squat, push, pull), {b["rounds"].lower()}', v
    if day == 'thursday':
        circuit(v, 'Circuit B — Hinge, Press, Row', b['rounds'], [
            ('Chin-up', b['pull']),
            ('Dumbbell bench press', b['bench']),
            ('One-arm dumbbell row', b['row']),
            ('Dumbbell Romanian deadlift', b['rdl']),
            ('Suitcase carry', b['carry']),
            ('Bird dog', '8 each side, 2-sec hold'),
            ('Bike, brisk', '2 min')])
        if b['rounds'] != '3 Rounds':
            v.note('Do the 4th round only if the first three felt solid.')
        return 'Circuit B', f'Circuit B (hinge, press, row), {b["rounds"].lower()}', v
    if day == 'friday':
        tw, n, title = lunch(v, 3)
        v.add('''            <div class="rest-message">
                <p>🛋️ No workout tonight.</p>
            </div>''')
        return 'Toolkit', f'Toolkit Day {n} at lunch; rest tonight', v
    if day == 'saturday':
        cardio(v, b['long'])
        return 'Long Cardio', f'Cardio {b["long"]}', v
    v.add('''            <div class="rest-message">
                <p>🛌 Full rest day.</p>
            </div>''')
    return 'Rest', 'Rest', v


# ---------------------------------------------------------------- Assemble the page
day_blocks, overview_weeks = [], []
summaries = {w: [] for w in range(1, WEEKS + 1)}
for day, name in DAYS:
    variants = []
    for week in range(1, WEEKS + 1):
        title, summary, v = build(day, week)
        summaries[week].append((day, name, summary))
        variants.append(f'''            <div class="week-variant" data-week="{week}">
            <h1>{name} — {title}</h1>
{chr(10).join(v.parts)}
            </div>''')
    if day == 'sunday':
        footer = '''            <div class="day-options">
                <button type="button" class="next-week-action" onclick="startNextWeek()">Start next week &rarr;</button>
            </div>'''
    else:
        footer = f'''            <div class="day-options">
                <button type="button" class="reset-action" onclick="resetDay('{day}')">Reset Day</button>
            </div>'''
    day_blocks.append(f'''        <!-- {day.upper()} -->
        <div id="{day}" class="workout-day">
{chr(10).join(variants)}
{footer}
        </div>''')

for week in range(1, WEEKS + 1):
    tw, first = toolkit_numbers(week, 1)
    items = '\n'.join(
        f'''                    <li><a href="#" onclick="setDay('{d}'); return false;"><strong>{nm}:</strong> {e(s)}</a></li>'''
        for d, nm, s in summaries[week])
    overview_weeks.append(f'''            <div class="week-variant" data-week="{week}">
                <div class="note" style="margin-top: 20px;"><strong>Week {week} of {WEEKS}:</strong> Mobility Toolkit Week {tw}, lessons {first}–{first + 2}.</div>
                <ul style="margin-top: 15px;" class="overview-list">
{items}
                </ul>
            </div>''')

day_ids = ', '.join(f"'{d}'" for d, _ in DAYS)
day_labels = ', '.join(f"{d}: '{nm[:3]}'" for d, nm in DAYS)
nav = '\n'.join(f'''                <button class="nav-btn" onclick="setDay('{d}')">{nm[:3]}</button>''' for d, nm in DAYS)

page = f'''<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>2027 Winter</title>
    <link rel="stylesheet" href="styles.css">
</head>

<body data-storage-prefix="{PREFIX}">
    <!-- Generated by scripts/build_winter_2027.py. Don't edit by hand. One .week-variant per day per week. -->

    <header>
        <div class="header-top">
            <a class="back-link" href="index.html" aria-label="All routines">&lsaquo; Routines</a>
            <div class="header-title">2027 Winter</div>
            <button class="menu-toggle" onclick="toggleMenu()" aria-label="Toggle Menu">☰</button>
        </div>
        <nav class="nav-container" id="navModal">
            <div class="nav-modal-content">
                <button class="close-btn" onclick="toggleMenu()">✕</button>
                <button class="nav-btn active" onclick="setDay('overview')">Days & Options</button>
{nav}
                <a class="nav-btn nav-link" href="index.html">All Routines</a>
            </div>
        </nav>

{modal_markup().rstrip()}
    </header>

    <main class="container">

        <div class="week-bar">
            <div class="stepper" role="group" aria-label="Plan week">
                <button type="button" class="step-btn" id="weekPrev" aria-label="Previous week">&lsaquo;</button>
                <span class="step-label" id="weekLabel">Week 1</span>
                <button type="button" class="step-btn" id="weekNext" aria-label="Next week">&rsaquo;</button>
            </div>
            <div class="stepper" role="group" aria-label="Day">
                <button type="button" class="step-btn" id="dayPrev" aria-label="Previous day">&lsaquo;</button>
                <span class="step-label" id="dayLabel">Overview</span>
                <button type="button" class="step-btn" id="dayNext" aria-label="Next day">&rsaquo;</button>
            </div>
        </div>

{(chr(10) + chr(10)).join(day_blocks)}

        <!-- OVERVIEW -->
        <div id="overview" class="workout-day active">
            <h1>Weekly Overview</h1>
{chr(10).join(overview_weeks)}

            <h1>Notes</h1>
            <ul class="overview-list notes-list" style="margin-top: 15px;">
                <li>Lunch on Mon, Wed and Fri: one Mobility Toolkit lesson. Each Toolkit week takes two weeks here (lessons 1–3, then 4–6), so the whole plan is 8 weeks.</li>
                <li>Tue and Thu nights are full-body circuits, on days without a Toolkit lesson. Between them they cover squats, hinges, push-ups and presses, pull-ups and rows, carries, and core (dead bugs and side planks Tuesday, suitcase carries and bird dogs Thursday). There's no overhead pressing because the Toolkit already works your shoulders at every lesson.</li>
                <li>All cardio is moderate: you should be able to talk in sentences. Nothing is all-out. Use the bike on no more than 2 of the 3 cardio nights.</li>
                <li>Circuits stay at 3 rounds and get harder through reps and weight. Weeks 7–8 allow an optional 4th round.</li>
                <li>{e(ZONE2)}</li>
                <li>Numbers go up every two weeks. If a week felt hard, stay on it another week.</li>
                <li>Missed a day? Skip it and carry on. Don't double up.</li>
            </ul>

            <h1>Options</h1>
            <ul class="overview-list" style="margin-top: 15px;">
                <li><button type="button" class="next-week-action" onclick="startNextWeek()"><strong>Start Next
                            Week:</strong> Clear all ticks and move to the next week</button></li>
                <li><button type="button" class="reset-action" onclick="resetWeek()"><strong>Reset Week:</strong>
                        Uncheck everything and reset to Round 1</button></li>
            </ul>
        </div>

    </main>

    <script>
        const WEEK_KEY = '{WEEK_KEY}';
        const WEEKS = {WEEKS};

        function getPlanWeek() {{
            try {{
                const saved = parseInt(localStorage.getItem(WEEK_KEY));
                if (saved >= 1 && saved <= WEEKS) return saved;
            }} catch (e) {{ }}
            return 1;
        }}

        // Show this week's version of every day and update the Week stepper
        function setPlanWeek(week) {{
            try {{ localStorage.setItem(WEEK_KEY, week); }} catch (e) {{ }}

            document.getElementById('weekLabel').textContent = `Week ${{week}}`;
            document.getElementById('weekPrev').disabled = week <= 1;
            document.getElementById('weekNext').disabled = week >= WEEKS;
            document.querySelectorAll('.week-variant').forEach(v => {{
                v.classList.toggle('active', parseInt(v.dataset.week) === week);
            }});
        }}

        // Clear this week's ticks and move forward; after the last week the plan starts over
        function startNextWeek() {{
            const current = getPlanWeek();
            const next = current >= WEEKS ? 1 : current + 1;
            const msg = current >= WEEKS
                ? `You finished Week ${{WEEKS}}. Clear all ticks and start the plan again at Week 1?`
                : `Clear all ticks and move from Week ${{current}} to Week ${{next}}?`;
            openConfirmModal(msg, () => {{
                clearWeekProgress();
                setPlanWeek(next);
                setDay('overview');
            }}, `Start Week ${{next}}`, 'Start');
        }}

        document.getElementById('weekPrev').addEventListener('click', () => setPlanWeek(getPlanWeek() - 1));
        document.getElementById('weekNext').addEventListener('click', () => setPlanWeek(getPlanWeek() + 1));
        setPlanWeek(getPlanWeek());

        // Day stepper: Overview, then Monday to Sunday. It follows setDay() wherever it's called from.
        const STEP_DAYS = ['overview', {day_ids}];
        const DAY_LABELS = {{ overview: 'Overview', {day_labels} }};
        let stepDay = 'overview';

        document.addEventListener('daychange', e => {{
            stepDay = e.detail;
            const i = STEP_DAYS.indexOf(stepDay);
            document.getElementById('dayLabel').textContent = DAY_LABELS[stepDay];
            document.getElementById('dayPrev').disabled = i <= 0;
            document.getElementById('dayNext').disabled = i >= STEP_DAYS.length - 1;
        }});
        document.getElementById('dayPrev').addEventListener('click', () => setDay(STEP_DAYS[STEP_DAYS.indexOf(stepDay) - 1]));
        document.getElementById('dayNext').addEventListener('click', () => setDay(STEP_DAYS[STEP_DAYS.indexOf(stepDay) + 1]));
    </script>
    <script src="app.js"></script>
</body>

</html>
'''
open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
print('ok', page.count('type="checkbox"'), 'checkboxes')
