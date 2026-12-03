"""Apply the updated website copy the client sent on 2026-12-03 ("ebi-newreq.pdf").

Source: docs/requests/UI-003-content-update.md

Unlike the 0002/0005 seeds this one *overwrites*: the client sent replacement
copy, so whatever is in these fields now is what they asked to change. Fields
the new copy does not mention (vision, mission, tagline, the existing preschool
sections, branch contact details) are left alone.
"""
from django.db import migrations

PRESCHOOL_NAME = 'London Kids International Preschool'

PRESCHOOL = {
    'name': PRESCHOOL_NAME,
    'descriptor': 'A Unit of Wisdom Group of Institutions',
    'welcome_heading': 'Welcome to ' + PRESCHOOL_NAME,
    'intro': (
        'At Wisdom, we believe that the early years of a child’s life are the most important for '
        'building confidence, curiosity, and a lifelong love for learning. In collaboration with '
        'London Kids Preschool, we provide a nurturing, safe, and stimulating environment where '
        'young learners can explore, discover, and grow.\n\n'
        'Our preschool program is designed to support the holistic development of children, '
        'focusing on intellectual, emotional, social, and physical growth. Through a blend of '
        'structured learning and creative play, we help children develop essential skills that '
        'prepare them for future academic success.'
    ),
    'about': (
        'London Kids International Preschool- A Unit of Wisdom Group of Institutions – Redhills '
        'provides quality early childhood education for children aged 2 to 6 years. The program '
        'follows a play-based and activity-oriented curriculum inspired by international preschool '
        'practices. It offers programs such as Playgroup, Nursery, Junior KG, and Senior KG. '
        'Children learn language, numbers, creativity, and social interaction through fun '
        'activities. Learning methods include storytelling, music, art, games, and hands-on '
        'experiences.\n\n'
        'The preschool focuses on confidence building and communication skills. We provide a safe, '
        'secure, and child-friendly learning environment. Our classrooms are clean, well-maintained, '
        'and equipped with age-appropriate materials. The program is supported by trained and caring '
        'educators. Children enjoy interactive learning spaces that encourage curiosity and '
        'creativity. Wisdom Coaching Centre collaborates with the trusted London Kids Preschool '
        'program. Our goal is to create a happy learning experience and a strong foundation for '
        'future academic success.'
    ),
    'admissions_note': (
        'Give your child the perfect start with an education that builds confidence, creativity, '
        'communication, and character.\n\n'
        'Enroll today and become a part of the ' + PRESCHOOL_NAME + ' family.'
    ),
}

# (names this program may currently have, new name, age range, intro, focus areas)
PROGRAMS = [
    (['Play Group'], 'Play Group', '2–3 Years',
     'At Wisdom, our Play Group program introduces toddlers aged 2–3 years to the joys of learning '
     'in a safe, nurturing, and stimulating environment. Through play-based activities, simple daily '
     'routines, and guided social interactions, children begin to explore their world, develop '
     'curiosity, and gain early cognitive and motor skills. Our teachers provide a warm, encouraging '
     'atmosphere where toddlers feel confident to express themselves, interact with peers, and '
     'experiment with new activities without fear. Each session is designed to support emotional '
     'security, sensory exploration, and the development of attention span, laying the groundwork '
     'for lifelong learning.',
     'Builds early social interaction and emotional intelligence.\n'
     'Stimulates cognitive and motor skill development.\n'
     'Encourages curiosity and love for learning.\n'
     'Provides a safe, hygienic, and child-friendly environment.\n'
     'Lays the foundation for independence and confidence.'),
    (['Nursery'], 'Nursery', '3–4 Years',
     'The Nursery program at WCC nurtures children aged 3–4 years by blending structured play with '
     'early learning concepts. Children are introduced to language, numbers, shapes, and colors, while '
     'simultaneously developing social skills, teamwork, and emotional awareness. Through interactive '
     'group activities and guided exploration, they become comfortable with classroom routines, '
     'cooperative learning, and following simple instructions. The program not only builds academic '
     'readiness but also encourages imagination, problem-solving, and self-expression, ensuring a '
     'well-rounded early learning experience.',
     'Strengthens foundational academic skills in literacy and numeracy.\n'
     'Encourages socialization and teamwork.\n'
     'Develops emotional awareness and confidence.\n'
     'Introduces children to structured routines and learning habits.\n'
     'Fosters creativity, curiosity, and cognitive growth.'),
    (['Junior KG (LKG)', 'Junior KG'], 'Junior KG', '4–5 Years',
     'In Junior KG, children are guided through interactive and activity-based learning to prepare '
     'for formal education. Our program emphasizes early reading, writing, counting, and logical '
     'thinking, while also cultivating critical thinking, creativity, and independent problem-solving. '
     'Small batch sizes and personalized attention ensure that each child’s strengths are nurtured, '
     'and areas for improvement are addressed proactively. Students learn to express themselves, '
     'collaborate with peers, and enjoy learning as a fun, confidence-building experience. By the end '
     'of Junior KG, children are academically prepared, socially aware, and emotionally confident, '
     'making the transition to Senior KG smooth and enjoyable.',
     'Builds strong literacy and numeracy foundations.\n'
     'Develops creativity, imagination, and problem-solving skills.\n'
     'Prepares children for structured learning and classroom discipline.\n'
     'Enhances social skills and peer collaboration.\n'
     'Boosts confidence, curiosity, and independence.'),
    (['Senior KG (UKG)', 'Senior KG'], 'Senior KG', '5–6 Years',
     'Senior KG at WCC provides advanced preparation for primary school, combining rigorous academic '
     'training with social, emotional, and leadership development. Children are introduced to reading, '
     'writing, mathematics, logical reasoning, and structured group projects, strengthening their '
     'conceptual understanding and analytical skills. Our activity-driven approach ensures that '
     'children not only excel academically but also develop self-confidence, effective communication, '
     'independence, and adaptability. By the end of Senior KG, children are fully equipped to handle '
     'primary school challenges with clarity, competence, and a love for learning.',
     'Ensures academic readiness for primary school in literacy, numeracy, and reasoning.\n'
     'Develops emotional intelligence, confidence, and social adaptability.\n'
     'Encourages independence, discipline, and structured learning habits.\n'
     'Builds leadership and decision-making skills at an early age.\n'
     'Fosters curiosity, creativity, and a lifelong love for learning.'),
]

DAYCARE = {
    'title': 'Day Care',
    'nav_label': 'Day Care',
    'layout': 'prose',
    'order': 0,
    'bullets': '',
    'outro': '',
    'intro': (
        'Our Day Care centre provides a safe, hygienic, and caring environment for children of working '
        'parents. It is designed to be a second home where children can learn, play, rest, and grow '
        'comfortably. The program includes structured learning, creative activities, supervised play, '
        'and rest periods to support overall development. Children participate in storytelling, art and '
        'craft, educational games, and group learning, which help improve cognitive skills, '
        'communication, and social interaction.\n\n'
        'The Redhills branch focuses on organized routines with engaging activities, while the Gandhi '
        'Nagar branch offers personalized care along with abacus training, Hindi classes, and tutorial '
        'support. Our facilities include child-safe infrastructure, hygienic classrooms, proper '
        'ventilation, and CCTV monitoring to ensure safety. We also maintain regular communication with '
        'parents about their child’s activities and progress, ensuring peace of mind while nurturing '
        'confident, happy, and well-disciplined children.'
    ),
}

TEAM = {
    'Prof. D. Ebinezer': {
        'role': 'Founder — Wisdom Coaching Centre, Redhills',
        'bio': (
            'Prof. D. Ebinezer, Founder of Wisdom Coaching Centre in Redhills, Chennai, brings over '
            'ten years of dedicated academic experience as a teacher and language trainer. He strongly '
            'believes in practical, activity-based learning methods that help students understand '
            'concepts deeply rather than memorize content.\n\n'
            'He is currently doing his research in English from Vel Tech University. He has published '
            'a book titled Speak English with Wisdom. He holds a Master of Philosophy (M.Phil.) from the '
            'University of Madras and a Master’s Degree in English Literature from Pachaiyappa’s '
            'College for Men, Chennai. His academic background in English and language training has '
            'shaped WCC’s reputation as a trusted centre for spoken English classes and academic '
            'excellence in Redhills.\n\n'
            'Under his leadership, Wisdom Group of Institutions has grown into a structured and '
            'student-focused educational institution known for discipline, clarity, and results.'
        ),
    },
    'Mrs. C. Dency Ebinezer': {
        'role': 'Director — Kindergarten & Academic Monitoring, Redhills Wing',
        'bio': (
            'Mrs. C. Dency Ebinezer holds a Master’s Degree in Computer Science and is a certified '
            'Montessori Diploma holder. She holds a certification in Speech Therapy. She leads early '
            'childhood education programs at the London Kids International Preschool- A Unit of Wisdom '
            'Group of Institutions, Redhills, ensuring structured, activity-based learning for preschool '
            'and kindergarten students.\n\n'
            'As a kindergarten expert in Redhills, Chennai, she focuses on foundational literacy, '
            'phonics training, and interactive classroom engagement. In addition to classroom teaching, '
            'she actively monitors student academic performance and maintains transparent communication '
            'with parents, strengthening trust and academic accountability.'
        ),
    },
}


def apply(apps, schema_editor):
    Brand = apps.get_model('institutions', 'Brand')
    Program = apps.get_model('institutions', 'Program')
    BrandSection = apps.get_model('institutions', 'BrandSection')
    Branch = apps.get_model('institutions', 'Branch')
    TeamMember = apps.get_model('institutions', 'TeamMember')

    preschool = Brand.objects.filter(slug='preschool').first()
    if preschool:
        Brand.objects.filter(pk=preschool.pk).update(**PRESCHOOL)
        # Only the seeded Redhills branch carries the old "Play School" name.
        Branch.objects.filter(brand=preschool, name__contains='Play School').update(
            name=PRESCHOOL_NAME + ' — Redhills',
        )

        for order, (names, name, age_range, intro, focus) in enumerate(PROGRAMS, start=1):
            fields = {'name': name, 'age_range': age_range, 'intro': intro,
                      'focus_areas': focus, 'order': order}
            if not Program.objects.filter(brand=preschool, name__in=names).update(**fields):
                Program.objects.create(brand=preschool, **fields)

        BrandSection.objects.update_or_create(brand=preschool, key='daycare', defaults=DAYCARE)

    wcc = Brand.objects.filter(slug='coaching-centre').first()
    if wcc:
        for name, fields in TEAM.items():
            TeamMember.objects.filter(brand=wcc, name=name).update(**fields)


class Migration(migrations.Migration):

    dependencies = [('institutions', '0008_brandsection_prose_layout')]

    # Not reversible in any useful sense: the previous copy is in 0002/0005 and git.
    operations = [migrations.RunPython(apply, migrations.RunPython.noop)]
