"""Slide storyboard for Fundamentals of Counseling Theories.

Design rules:
- 1920x1080 locked frame: NO zoom, NO scale transforms anywhere.
- Entrances: wipe-reveal, staggered rise-and-fade (translate Y), fly-in from right (translate X),
  cascade opacity, stroke draw-on, split curtain.
- Footer credit exact on every slide.
- Encomium appears ONLY on slide 000 (intro cover).
"""

FOOTER = "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA"
COURSE = "MASTER IN CHILDREN AND ADOLESCENT COUNSELING"

# Each slide: dict(id, chunk, module, kicker, title, kind, ...)
SLIDES = []

def add(chunk, module, kicker, title, kind="content", **kw):
    d = dict(id=len(SLIDES), chunk=chunk, module=module, kicker=kicker,
             title=title, kind=kind)
    d.update(kw)
    SLIDES.append(d)

# ---------------------------------------------------------------- MODULE 00
add(0, "00", "OPENING LECTURE", "Fundamentals of Counseling Theories", "cover",
    subtitle="A Graduate Lecture for Children and Adolescent Counseling",
    tribute=("With deep academic respect, we acknowledge Professor Adeleke Daniel Durojaiye (PhD), "
             "President and Chancellor of Triune Biblical University Global Extension, USA "
             "(Shirley, New York), for visionary leadership, educational excellence, and "
             "expanding access to rigorous graduate scholarship worldwide."),
    image="assets/cover-art-hyperphotorealistic.png",
    bullets=[
        "Theory as a map for understanding young people",
        "Simple English and everyday examples",
        "Academic, professional, and practice-ready",
    ])
add(0, "00", "COURSE FRAMING", "How This Lecture Works", "content",
    bullets=[
        "Fifteen structured modules, from foundations to ethical practice",
        "Every idea is explained in simple English with everyday examples",
        "Animated diagrams show how each theory works in real situations",
        "No single theory holds the whole truth — learn to choose with care",
    ],
    example="Think of theories as different lamps in the same room: each reveals something the others leave in shadow.",
    takeaway="Study the map before you pick up the tools.")

# ---------------------------------------------------------------- MODULE 01
add(1, "01", "MODULE ONE · FOUNDATIONS", "What Is a Counseling Theory?", "section_opener",
    bullets=["A careful, organised map of how people grow, feel, and behave",
             "Tested and refined through professional use",
             "Three jobs: understand, decide, and explain"])
add(1, "01", "DEFINITION", "Three Jobs of a Theory", "content",
    bullets=[
        "Understand what is happening beneath the surface",
        "Decide what to do next in the counseling room",
        "Explain our choices to supervisors, parents, and the young person",
        "Warm intentions are vital — but warmth alone is not a plan",
    ],
    example="A seven-year-old hides under the table when a new baby arrives. Behaviour is a message; theory helps us read it.",
    takeaway="Theory turns good intentions into defensible professional practice.")
add(2, "01", "KEY DISTINCTION", "Theory · Approach · Technique", "diagram",
    diagram="hierarchy",
    caption="The architectural plan, the building method, and the tools in the toolbox.")
add(2, "01", "PRACTICE", "Never Reach for the Tool First", "example",
    situation="You learn a calming breathing exercise and want to use it with every child.",
    analysis="A hammer is useful only when you know what house you are building. The same tool serves different goals under different theories.",
    action="Ask first: What is my theory of what is happening here? Then choose the technique.")
add(3, "01", "WHY CHILDREN", "Young People Are Not Small Adults", "content",
    bullets=[
        "Brain, language, and sense of self are still developing",
        "Distress often appears as behaviour, not clear words",
        "Family, school, peers, and play make up their world",
        "Theory protects the child from mislabelling",
    ],
    example="Anxiety in an adult may sound like 'I am worried.' In a nine-year-old it may look like Monday stomach aches or tight dark drawings.",
    takeaway="Read the signal accurately before naming the child.")

# ---------------------------------------------------------------- MODULE 02
add(4, "02", "MODULE TWO · HISTORY", "The Six Great Lineages", "section_opener",
    bullets=["Psychodynamic · Behavioral · Cognitive", "Humanistic · Developmental & Ecological",
             "Family Systems · Brief, Narrative & Trauma-Informed"],
    image="assets/opener-adolescent.jpg")
add(4, "02", "CONCEPT MAP", "A Map of Counseling Theories", "diagram",
    diagram="lineages",
    caption="Each lineage shines a lamp on a different part of the same room.")
add(5, "02", "TIMELINE", "How the Ideas Grew: 1890s – 1940s", "diagram",
    diagram="timeline_early",
    caption="Freud, Pavlov, Watson, Rogers, Piaget, Erikson, Bateson.")
add(6, "02", "TIMELINE", "How the Ideas Grew: 1950s – Today", "diagram",
    diagram="timeline_late",
    caption="Skinner, Ellis & Beck, Bowlby & Ainsworth, family therapy, SFBT, narrative, trauma-informed care.")
add(6, "02", "PATTERN", "Every Generation Corrects the Last", "content",
    bullets=[
        "Each era kept what was useful and challenged the blind spots",
        "Behaviourism pushed back on untestable inner speculation",
        "Cognitive theory added the missing bridge of meaning",
        "Systems and brief approaches widened the lens to context and solutions",
    ],
    example="No theory is a disposable relic: older ideas still guide modern attachment and play therapy.",
    takeaway="History is a conversation, not a competition.")

# ---------------------------------------------------------------- MODULE 03
add(7, "03", "MODULE THREE · PSYCHODYNAMIC", "Mind in Motion", "section_opener",
    bullets=["Freud's iceberg: conscious, preconscious, unconscious",
             "Hidden feelings shape ordinary choices",
             "Meaning lives inside behaviour"],
    image="assets/opener-play-therapy.jpg")
add(7, "03", "ANATOMY OF THE MIND", "The Iceberg of the Mind", "diagram",
    diagram="iceberg",
    caption="Small tip above the water; vast unseen forces below.")
add(8, "03", "EVERYDAY EXAMPLE", "What the Behaviour Is Trying to Say", "example",
    situation="A six-year-old begins wetting the bed two weeks after a new baby joins the family.",
    analysis="Psychodynamic listening asks about unspoken jealousy, fear of losing place, and the longing to be held.",
    action="Make space for the feeling, support the parents, and help the child find words — do not shame.")
add(9, "03", "DEVELOPMENT", "Erikson's Psychosocial Ladder", "diagram",
    diagram="erikson",
    caption="Trust · Autonomy · Initiative · Industry · Identity.")
add(9, "03", "ADOLESCENCE", "Arguing About Rules Is Often Identity Work", "content",
    bullets=[
        "Infancy: trust versus mistrust",
        "Early childhood: autonomy versus shame and doubt",
        "School age: industry versus inferiority",
        "Adolescence: identity versus role confusion",
    ],
    example="A teenager who questions every household rule may be doing the necessary work of becoming themselves.",
    takeaway="Understanding the stage changes the way we respond.")
add(10, "03", "ATTACHMENT", "Bowlby & Ainsworth: The Secure Base", "diagram",
    diagram="attachment",
    caption="Responsive care → secure base → confident exploration.")
add(11, "03", "IN THE ROOM", "Attachment at the School Door", "example",
    situation="A four-year-old cries and clings to her mother at the classroom door each morning.",
    analysis="How does mother say goodbye? What happens on return? These details reveal the child's inner relationship model.",
    action="Work with the caregiver too: warm, predictable, on-time goodbyes build trust.")
add(12, "03", "DEEPER CONCEPTS", "Defences and Transference", "content",
    bullets=[
        "Defences protect a young mind from painful feelings",
        "'I don't care' may be denial, not indifference",
        "Transference: earlier relationship feelings arrive in the counseling room",
        "Never tear down a defence abruptly — make safety first",
    ],
    example="A child who expects every adult to leave may test the counselor by pushing them away.",
    takeaway="Gently name what you notice; do not take it personally.")
add(12, "03", "SUMMARY", "Four Lenses, One Child", "comparison",
    columns=[
        ("Psychodynamic", "Looks beneath behaviour for hidden meaning"),
        ("Behavioral", "Maps rewards and consequences"),
        ("Cognitive", "Examines thoughts behind feelings"),
        ("Humanistic", "Offers acceptance and trusts growth"),
    ],
    caption="A ten-year-old lying about homework, viewed four ways.")

# ---------------------------------------------------------------- MODULE 04
add(13, "04", "MODULE FOUR · BEHAVIORAL", "How Behaviour Is Learned", "section_opener",
    bullets=["Classical conditioning: learning by association",
             "Operant conditioning: learning from consequences",
             "Observable, measurable, changeable"],
    image="assets/opener-developmental.jpg")
add(13, "04", "CLASSICAL", "Pavlov: When a Sound Carries Fear", "diagram",
    diagram="classical",
    caption="A neutral signal becomes linked with a powerful event.")
add(14, "04", "OPERANT", "Skinner's Four Consequences", "diagram",
    diagram="reinforcement",
    caption="Reinforcement strengthens; punishment reduces; extinction fades.")
add(15, "04", "EVERYDAY EXAMPLE", "Accidental Reinforcement at Home", "example",
    situation="A seven-year-old calls 'Mum!' ten times after bedtime; each time the parent walks in to say 'Go to sleep.'",
    analysis="From the child's view, calling out reliably earns attention — attention is the reward.",
    action="One calm goodnight check, then no further conversation; reinforce staying in bed.")
add(16, "04", "SCHEDULES", "Continuous, Intermittent & Shaping", "content",
    bullets=[
        "Continuous reward works fastest when teaching a new skill",
        "Intermittent reward makes a learned habit more lasting",
        "Shaping = rewarding small steps toward the goal",
        "Predictable, consistent consequences are kinder than anger",
    ],
    example="Reward five minutes of sitting at the dinner table, then seven, then ten — build success step by step.",
    takeaway="Reward the direction you want to grow.")
add(17, "04", "SOCIAL LEARNING", "Bandura: Children Learn by Watching", "diagram",
    diagram="modelling",
    caption="Observe → Model → Self-efficacy ('I can do this').")
add(17, "04", "PRAISE", "Praise Effort, Not Only Talent", "content",
    bullets=[
        "Modelling shapes language, manners, and emotional habits",
        "Self-efficacy grows through small, genuine successes",
        "'You kept trying' builds resilience better than 'You are clever'",
        "Adults model regulation simply by staying calm",
    ],
    example="A child who sees an adult take a slow breath when frustrated is learning a coping skill without a single lecture.",
    takeaway="Your calm presence is already an intervention.")

# ---------------------------------------------------------------- MODULE 05
add(18, "05", "MODULE FIVE · COGNITIVE", "The Meaning Between Event and Response", "section_opener",
    bullets=["Automatic thoughts and deeper beliefs",
             "Beck, Ellis, and Meichenbaum",
             "Collaborative, structured, here-and-now"],
    image="assets/opener-adolescent.jpg")
add(18, "05", "CORE MODEL", "The Thought–Feeling–Behaviour Triangle", "diagram",
    diagram="cbt_triangle",
    caption="Not the event itself, but the meaning we attach to it, drives the response.")
add(19, "05", "EVERYDAY EXAMPLE", "The Two-Hour Silence", "example",
    situation="A sixteen-year-old sends a message to a friend; there is no reply for two hours.",
    analysis="Automatic thought: 'She is angry with me; nobody likes me.' Feeling: shame. Behaviour: withdraw or snap at a sibling.",
    action="Test the evidence and build a balanced thought: 'She may be busy; last week we had a lovely conversation.'")
add(19, "05", "PROCESS", "Five Steps of CBT", "diagram",
    diagram="cbt_steps",
    caption="Situation → Emotion → Thought → Evidence → Balanced alternative.")
add(20, "05", "DEVELOPMENT", "Piaget's Four Stages of Thinking", "diagram",
    diagram="piaget",
    caption="Match the method to the child's stage, never the other way around.")
add(21, "05", "THINKING TRAPS", "Common Cognitive Distortions", "content",
    bullets=[
        "All-or-nothing: 'If I do not get an A, I am a failure'",
        "Mind reading: 'Everyone thinks I am stupid'",
        "Catastrophising: 'One missed test ruins everything'",
        "Emotional reasoning, overgeneralisation, and 'should' statements",
    ],
    example="Naming the trap helps: 'Oh, that is mind reading again.' The thought loses some power.",
    takeaway="Give the young person a shared language, not a label.")
add(22, "05", "REBT", "Ellis's A–B–C–D–E Sequence", "diagram",
    diagram="abcde",
    caption="Dispute rigid 'musts' and build flexible, workable beliefs.")
add(23, "05", "CHILD ADAPTATION", "Self-Instructional Training", "content",
    bullets=[
        "Meichenbaum: talk yourself through a task step by step",
        "Out loud → whisper → silent inner voice",
        "Useful for impulse control and anxious avoidance",
        "'Pause. What is the question? One step at a time. Check.'",
    ],
    example="A teenager before a hard talk: 'Pause. What do I want to say? Use an I-statement. Listen.'",
    takeaway="Small spoken steps become self-control.")
add(24, "05", "LIMITS", "When CBT Needs Adapting", "content",
    bullets=[
        "Requires enough language, attention, and developmental capacity",
        "Use fewer words and more play with younger children",
        "Never imply 'if you thought right, you would not feel bad'",
        "Safety, food, and calm come before evidence lists",
    ],
    example="Asking a hungry, frightened child to list evidence against a fear is the wrong tool at the wrong moment.",
    takeaway="Feelings are valid; tools must fit the moment.")

# ---------------------------------------------------------------- MODULE 06
add(25, "06", "MODULE SIX · HUMANISTIC", "What Blocks Growth?", "section_opener",
    bullets=["Rogers: empathy, genuineness, acceptance",
             "Maslow: basic needs before self-actualisation",
             "Adler & Axline: belonging and play"],
    image="assets/opener-play-therapy.jpg")
add(25, "06", "CORE CONDITIONS", "Rogers's Three Pillars of Change", "diagram",
    diagram="rogers",
    caption="Congruence · Unconditional positive regard · Accurate empathy.")
add(26, "06", "EMPATHY", "Listen Before You Advise", "example",
    situation="A twelve-year-old says: 'I hate my new school.'",
    analysis="Advice ('Just be friendly') closes the door. Reflection opens it: 'Tell me what it is like there.'",
    action="Hold acceptance while the child discovers their own next step.")
add(27, "06", "NEEDS", "Maslow's Hierarchy in School Life", "diagram",
    diagram="maslow",
    caption="Physiological → Safety → Belonging → Esteem → Actualisation.")
add(28, "06", "BELONGING", "Adler: Significance and Encouragement", "content",
    bullets=[
        "People strive to feel significant and connected",
        "Misbehaviour can be a mistaken search for a place",
        "Ask: 'What is this behaviour trying to achieve?'",
        "Encourage effort and cooperation, not only winning",
    ],
    example="The class clown gets noticed even when the attention is negative; the bully may feel powerful yet frightened inside.",
    takeaway="Belonging should not depend on being the best.")
add(29, "06", "PLAY", "Axline: Play Is the Child's Language", "diagram",
    diagram="playtherapy",
    caption="Follow the lead · Reflect feelings · Hold firm, warm limits.")
add(30, "06", "INTEGRATION CHECK", "Four Lenses on One Behaviour", "comparison",
    columns=[
        ("Psychodynamic", "What fear or shame might the lie protect?"),
        ("Behavioral", "Did the lie successfully avoid a consequence?"),
        ("Cognitive", "'If I admit it, they will think I am dumb'"),
        ("Humanistic", "What feels unsafe about being honest here?"),
    ],
    caption="A ten-year-old who has started lying about homework.")

# ---------------------------------------------------------------- MODULE 07
add(31, "07", "MODULE SEVEN · DEVELOPMENT", "Typical, Concerning, and Possible", "section_opener",
    bullets=["Kohlberg: how moral reasoning matures",
             "Vygotsky: learning happens between people first",
             "Bronfenbrenner: the whole ecology"],
    image="assets/opener-developmental.jpg")
add(31, "07", "MORAL REASONING", "Kohlberg's Levels", "diagram",
    diagram="kohlberg",
    caption="Consequences → Rules and approval → Social contract → Principles.")
add(32, "07", "SCAFFOLDING", "Vygotsky's Zone of Proximal Development", "diagram",
    diagram="vygotsky",
    caption="With help today → independent tomorrow.")
add(33, "07", "ECOLOGY", "Bronfenbrenner's Nested Systems", "diagram",
    diagram="ecological",
    caption="Micro · Meso · Exo · Macro · Chrono.")
add(33, "07", "APPLICATION", "Look at the Soil, Not Only the Seed", "content",
    bullets=[
        "Microsystem: family, school, friends, the counseling room",
        "Mesosystem: how home and school communicate",
        "Exosystem: work hours, housing, transport, funding",
        "Macrosystem & Chronosystem: culture, laws, and change over time",
    ],
    example="A child may be wilting because of the soil — a parent's night shifts or a school transition — not because of the seed.",
    takeaway="Assess the whole ecology before blaming the individual.")

# ---------------------------------------------------------------- MODULE 08
add(34, "08", "MODULE EIGHT · FAMILY SYSTEMS", "The Individual in a Living Network", "section_opener",
    bullets=["One person's change affects everyone",
             "Symptoms can hold a family pattern in place",
             "Work with relationships, not only the identified client"],
    image="assets/opener-developmental.jpg")
add(34, "08", "FUNCTION", "When a Symptom Serves the System", "diagram",
    diagram="familyloop",
    caption="Teen distress ↔ parental conflict avoided ↔ reduced overt tension.")
add(35, "08", "BOWEN", "Differentiation & Triangulation", "diagram",
    diagram="genogram",
    caption="A three-generation map of relationships, patterns, and triangles.")
add(36, "08", "STRUCTURE", "Minuchin: Boundaries & Subsystems", "diagram",
    diagram="boundaries",
    caption="Parental subsystem · Sibling subsystem · Clear but flexible boundaries.")
add(37, "08", "COMMUNICATION", "Satir: From Blame to Honest Requests", "example",
    situation="Father: 'He is lazy.' Mother: 'She is too hard on him.' Teen: 'I don't care.'",
    analysis="Everyone defends a position instead of sharing what they actually need: rest, fairness, or to be heard.",
    action="Help each person state a feeling and a concrete request without blaming.")

# ---------------------------------------------------------------- MODULE 09
add(38, "09", "MODULE NINE · BRIEF & NARRATIVE", "Solutions, Exceptions & New Stories", "section_opener",
    bullets=["Solution-Focused Brief Therapy: build the preferred future",
             "Narrative Therapy: separate the person from the problem",
             "Respectful, non-blaming, practical"],
    image="assets/opener-adolescent.jpg")
add(38, "09", "SFBT TOOLS", "The 0–10 Scaling Ladder & Miracle Question", "diagram",
    diagram="scaling",
    caption="'What would move you up just one point?'")
add(39, "09", "NARRATIVE", "Externalising the Problem", "diagram",
    diagram="externalise",
    caption="'I am bad' → 'The Worry Monster shows up when I open my maths book.'")
add(40, "09", "PACING", "Brief Is Not Shallow", "content",
    bullets=[
        "Look for exceptions: when was the problem slightly weaker?",
        "Thicken the alternative story with unique outcomes",
        "Do not rush past grief, trauma, or real danger",
        "Sometimes steady presence comes before future-building",
    ],
    example="A boy labelled 'aggressive' once stopped himself and walked away for water — evidence of self-control worth naming.",
    takeaway="Timing is part of clinical judgement.")

# ---------------------------------------------------------------- MODULE 10
add(41, "10", "MODULE TEN · EXPRESSIVE", "When Words Are Not Enough", "section_opener",
    bullets=["Play, art, sand tray, music, movement",
             "Gestalt awareness in the present moment",
             "Existential questions for adolescents"],
    image="assets/opener-play-therapy.jpg")
add(41, "10", "MODALITIES", "The Expressive Modalities Matrix", "diagram",
    diagram="modalities",
    caption="The medium serves the relationship — not the other way around.")
add(41, "10", "PRACTICE NOTE", "The Meaning Belongs to the Child", "content",
    bullets=[
        "Do not interpret a drawing like a secret code",
        "Ask the child to tell the story of what they made",
        "Use the child's natural language: play and symbol",
        "Keep warm, predictable safety limits",
    ],
    example="You may hit the clay, but I will not let you hit me, and I will keep us both safe.",
    takeaway="Freedom inside a reliable frame.")

# ---------------------------------------------------------------- MODULE 11
add(42, "11", "MODULE ELEVEN · TRAUMA & STRENGTHS", "Safety Before Insight", "section_opener",
    bullets=["'What happened to you?' not 'What is wrong with you?'",
             "Six trauma-informed principles",
             "Strengths and protective factors"],
    image="assets/opener-adolescent.jpg")
add(42, "11", "PRINCIPLES", "Six Trauma-Informed Principles", "diagram",
    diagram="trauma_principles",
    caption="Safety · Trust · Peer support · Collaboration · Choice · Cultural sensitivity.")
add(43, "11", "SEQUENCE", "Safety → Regulation → Relationship → Learning", "diagram",
    diagram="trauma_flow",
    caption="Regulate the nervous system before inviting reflection.")
add(43, "11", "CRISIS", "When Safety Comes First", "content",
    bullets=[
        "Panic, self-harm disclosure, or immediate risk: act to protect",
        "Activate the safeguarding plan and appropriate referral",
        "Consult supervisors and follow the law and agency policy",
        "Theoretical elegance is never more important than safety",
    ],
    example="Agree on a simple signal that means 'I need a break' before exploring sensitive material.",
    takeaway="Stabilise first; explore later.")
add(44, "11", "STRENGTHS", "Positive Youth Development", "content",
    bullets=[
        "Ask what is already working, not only what is wrong",
        "Notice loyalty, courage, humour, curiosity, and care",
        "Provide supportive relationships and real opportunities to contribute",
        "One stable, caring adult is a powerful protective factor",
    ],
    example="A teenager who argues with every teacher may be fiercely loyal to a younger sibling and quick to notice unfairness.",
    takeaway="Your steady presence is never a small thing.")

# ---------------------------------------------------------------- MODULE 12
add(45, "12", "MODULE TWELVE · INTEGRATION", "Choosing With Discipline", "section_opener",
    bullets=["Common factors and the therapeutic alliance",
             "Evidence-based practice",
             "A five-step decision path"],
    image="assets/opener-adolescent.jpg")
add(45, "12", "COMMON FACTORS", "What Works Across All Theories", "diagram",
    diagram="common_factors",
    caption="Alliance · Empathy · Hope · Agreed goals · Research-informed tools.")
add(46, "12", "DECISION TREE", "A Five-Step Decision Path", "diagram",
    diagram="decision_tree",
    caption="Safety → Development → Maintaining pattern → Client goals → Review.")
add(46, "12", "MATCHING", "Matching the Pattern to the Tool", "comparison",
    columns=[
        ("Reward loop", "Behavioral mapping & consistent consequences"),
        ("Painful meaning", "Cognitive restructuring & evidence testing"),
        ("Relationship rupture", "Attachment & relational repair"),
        ("Family pattern", "Systems boundaries & communication"),
    ],
    caption="Assessment before technique: integration with a reason.")

# ---------------------------------------------------------------- MODULE 13
add(47, "13", "MODULE THIRTEEN · ETHICS", "Trust Made Visible", "section_opener",
    bullets=["Beneficence, nonmaleficence, autonomy, justice",
             "Confidentiality with minors",
             "Consent, assent, and clear boundaries"],
    image="assets/opener-developmental.jpg")
add(47, "13", "CONFIDENTIALITY", "Confidentiality With Minors", "diagram",
    diagram="confidentiality",
    caption="Private space by default; clear, explained limits for safety.")
add(48, "13", "PRACTICE", "Consent, Boundaries & Self-Awareness", "content",
    bullets=[
        "Guardian consent plus the young person's willing assent",
        "Explain limits in words the child can understand from session one",
        "Avoid dual roles: teacher, neighbour, family friend",
        "Supervision, documentation, and cultural humility protect practice",
    ],
    example="Share general progress ('We are working on a calm bedtime routine'), not private details that break trust.",
    takeaway="When in doubt: pause, consult, document, and centre safety.")

# ---------------------------------------------------------------- MODULE 14
add(49, "14", "MODULE FOURTEEN · CASE STUDY", "Amara, Thirteen Years Old", "section_opener",
    bullets=["Quiet at lunch, stomach aches on school mornings",
             "Snaps at her younger brother",
             "Used to love school — what changed?"],
    image="assets/opener-adolescent.jpg")
add(49, "14", "CASE · PART ONE", "Four Lenses on Amara", "comparison",
    columns=[
        ("Psychodynamic", "Unspoken worries after a move or loss"),
        ("Attachment", "Availability of a steady, comforting adult"),
        ("Behavioral", "Does being excused relieve distress and maintain it?"),
        ("Cognitive", "'My friends have replaced me' — check the evidence"),
    ],
    caption="The same story, illuminated four ways.")
add(50, "14", "CASE · PART TWO", "Four More Lenses on Amara", "comparison",
    columns=[
        ("Family Systems", "Father's absences, mother's tiredness, lost family conversation"),
        ("Solution-Focused", "Exceptions and one small step up the 0–10 scale"),
        ("Narrative", "Name the 'Loneliness Story'; notice resistance to it"),
        ("Trauma-Informed", "Check gently for bullying or loss; ensure choice and safety"),
    ],
    caption="None is wrong. Each holds a partial truth.")
add(50, "14", "INTEGRATED PLAN", "Putting It Together Responsibly", "diagram",
    diagram="integrated_plan",
    caption="Safety & relationship → caregiver work → gentle child tools → measure agreed goals.")
add(51, "14", "STUDY GUIDE", "What to Remember: Parts 1–4", "content",
    bullets=[
        "A theory is an organised, testable map of development and change",
        "Distinguish theory, approach, and technique",
        "Match methods to developmental stage and culture",
        "Young people are not small adults: behaviour is communication",
    ],
    example="A child who wets the bed after a new baby, a bedtime call that earns attention, a delayed reply read as rejection.",
    takeaway="Everyday examples are the laboratory of theory.")
add(52, "14", "STUDY GUIDE", "What to Remember: Parts 5–7", "content",
    bullets=[
        "Integration is disciplined: safety, development, pattern, goals, evidence",
        "Ethics frames every method: transparent confidentiality, assent, boundaries, supervision",
        "The relationship is the foundation on which every theory rests",
        "Excellence in practice means staying curious, humble, and accountable",
    ],
    example="Amara's plan might combine caregiver support, attachment repair, cognitive tools, and scaling — reviewed every few sessions.",
    takeaway="Thank you for studying with us. We wish you excellence with children and adolescents.")
add(52, "14", "CLOSING", "Fundamentals of Counseling Theories", "closing",
    subtitle="Master in Children and Adolescent Counseling",
    bullets=["Academic · Professional · Child-Centred · Evidence-Informed"])
